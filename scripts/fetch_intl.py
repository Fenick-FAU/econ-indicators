#!/usr/bin/env python3
"""Fetch country-comparison data into data/intl/ (one file per dataset in content/intl.py).

Sources (no API keys):
  * World Bank, World Development Indicators API: https://api.worldbank.org/v2/
    Each file stores the indicator's own name, definition (sourceNote) and source organization, verbatim.
  * IMF DataMapper API: https://www.imf.org/external/datamapper/api/
    Each file stores the IMF's own label, description and source (database and vintage), verbatim.
    World Economic Outlook series include forecasts. Years that have not yet ended when the data are
    fetched are marked as projections (projection_from); the page labels them so.

A file is rewritten only when its data change, so daily runs don't grow the repository. If a source fails,
the last good file is kept and the failure is listed in data/status.json under "intl".
"""
from __future__ import annotations

import datetime as dt
import json
import os
import sys
import time
import urllib.error
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from content.intl import IMF_GROUPS, IMF_GROUP_NAMES, INTL, WB_AGGREGATES  # noqa: E402

DATA_DIR = Path(os.environ.get("DATA_DIR", ROOT / "data"))
OUT = DATA_DIR / "intl"
STATUS_FILE = DATA_DIR / "status.json"
WB = "https://api.worldbank.org/v2/"
IMF = "https://www.imf.org/external/datamapper/api/"
UA = {"User-Agent": "econ-indicators course page (GitHub Actions)"}
FIRST_YEAR = 1800


def now_utc() -> str:
    return dt.datetime.now(dt.timezone.utc).replace(microsecond=0).isoformat()


def get(url: str):
    last = None
    for attempt in range(4):
        try:
            with urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=120) as r:
                return json.load(r)
        except urllib.error.HTTPError as e:
            last = f"HTTP {e.code}"
            if e.code in (400, 404):
                break
        except Exception as e:  # network errors, timeouts, bad JSON
            last = f"{type(e).__name__}: {e}"
        time.sleep(2 ** attempt * 3)
    raise RuntimeError(f"{url.split('?')[0]}: {last}")


def sig(v: float) -> float:
    """Round to 4 significant digits (keeps files small; finer than any source's precision for these series)."""
    if v == 0:
        return 0.0
    return float(f"{v:.4g}")


# ---------------------------------------------------------------- countries

def countries() -> dict:
    """iso3 -> {name, region, income, agg} from the World Bank, plus IMF-only groups."""
    rows = get(WB + "country?format=json&per_page=400")[1]
    out = {}
    for c in rows:
        agg = c["region"]["id"] == "NA"
        if agg and c["id"] not in WB_AGGREGATES:
            continue
        out[c["id"]] = {"name": c["name"].strip(), "region": c["region"]["value"].strip() if not agg else "",
                        "income": c["incomeLevel"]["value"].strip() if not agg else "", "agg": agg}
    for code, name in IMF_GROUP_NAMES.items():
        out[code] = {"name": name, "region": "", "income": "", "agg": True}
    return out


# ---------------------------------------------------------------- World Bank

def wb_dataset(code: str, known: dict) -> dict:
    meta = get(WB + f"indicator/{code}?format=json")[1][0]
    this_year = dt.date.today().year
    page, rows = 1, []
    while True:
        res = get(WB + f"country/all/indicator/{code}?format=json&date=1960:{this_year}&per_page=20000&page={page}")
        rows += res[1] or []
        if page >= res[0]["pages"]:
            break
        page += 1
    data: dict[str, list] = {}
    for r in rows:
        iso = r.get("countryiso3code") or ""
        if iso not in known or r["value"] is None:
            continue
        data.setdefault(iso, []).append([int(r["date"]), sig(r["value"])])
    for v in data.values():
        v.sort()
    return {"source": "World Bank, World Development Indicators",
            "source_url": f"https://data.worldbank.org/indicator/{code}",
            "api_url": WB + f"indicator/{code}",
            "license": "CC BY 4.0",
            "name": meta["name"].strip(), "definition": " ".join((meta.get("sourceNote") or "").split()),
            "organization": " ".join((meta.get("sourceOrganization") or "").split()),
            "updated": res[0].get("lastupdated"), "projection_from": None, "data": data}


# ---------------------------------------------------------------- IMF

_imf_meta = {}


def imf_dataset(code: str, known: dict) -> dict:
    if not _imf_meta:
        _imf_meta.update(get(IMF + "v2/indicators")["indicators"])
    meta = _imf_meta.get(code)
    if not meta:
        raise RuntimeError(f"IMF indicator {code} not listed")
    vals = get(IMF + f"v1/{code}")["values"][code]
    data = {}
    for k, series in vals.items():
        iso = IMF_GROUPS.get(k, k)
        if iso not in known or (k not in IMF_GROUPS and known[iso]["agg"]):
            continue
        pts = sorted([int(y), sig(v)] for y, v in series.items() if v is not None and int(y) >= FIRST_YEAR)
        if pts:
            data[iso] = pts
    dataset = meta.get("dataset", "")
    weo = dataset in ("WEO", "FM")
    return {"source": f"International Monetary Fund, {meta.get('source', '').strip()}",
            "source_url": f"https://www.imf.org/external/datamapper/{code}",
            "api_url": IMF + f"v1/{code}",
            "license": "IMF terms: free reuse with attribution",
            "name": " ".join(meta.get("label", "").split()),
            "definition": " ".join((meta.get("description") or "").split()),
            "organization": "International Monetary Fund",
            "unit_text": meta.get("unit"),
            "updated": (meta.get("last-modified") or "")[:10],
            # Years not yet over when fetched cannot be actual data, and the IMF marks where its projections
            # begin (projection-year); the earlier of the two is used, so a forecast is never shown as actual.
            "projection_from": min(dt.date.today().year, int(meta.get("projection-year") or 9999)) if weo else None,
            "data": data}


# ---------------------------------------------------------------- main

def write_if_changed(path: Path, obj: dict) -> bool:
    text = json.dumps(obj, separators=(",", ":"), sort_keys=True) + "\n"
    if path.exists() and path.read_text() == text:
        return False
    path.write_text(text)
    return True


def main() -> int:
    OUT.mkdir(parents=True, exist_ok=True)
    failures = []
    try:
        known = countries()
        write_if_changed(OUT / "countries.json", known)
    except Exception as e:
        failures.append({"series": "World Bank country list", "what": "fetch", "error": str(e)[:300]})
        cf = OUT / "countries.json"
        known = json.loads(cf.read_text()) if cf.exists() else {}
    for key, spec in INTL.items():
        what = f"{'World Bank' if spec['src'] == 'wb' else 'IMF'} {spec['code']} ({key})"
        try:
            if not known:
                raise RuntimeError("no country list")
            ds = wb_dataset(spec["code"], known) if spec["src"] == "wb" else imf_dataset(spec["code"], known)
            if not ds["data"]:
                raise RuntimeError("no data returned")
            ds["key"] = key
            changed = write_if_changed(OUT / f"{key}.json", ds)
            print(f"ok   {what}: {len(ds['data'])} countries{' (changed)' if changed else ''}")
        except Exception as e:
            failures.append({"series": what, "what": "fetch", "error": str(e)[:300]})
            print(f"FAIL {what}: {e}", file=sys.stderr)
        time.sleep(0.5)
    status = json.loads(STATUS_FILE.read_text()) if STATUS_FILE.exists() else {}
    prev = status.get("intl", {})
    status["intl"] = {"last_attempt": now_utc(),
                      "last_success": now_utc() if not failures else prev.get("last_success"),
                      "failures": failures}
    STATUS_FILE.write_text(json.dumps(status, indent=1) + "\n")
    return 0  # never fail the workflow: the page keeps the last good data and shows a status note


if __name__ == "__main__":
    sys.exit(main())
