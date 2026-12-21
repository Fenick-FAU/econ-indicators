#!/usr/bin/env python3
"""Fetch FRED series into data/fred.json.

Needs the environment variable FRED_API_KEY. If a series (or the whole run) fails,
the last good copy of that series is kept and the failure is listed in
data/status.json so the page can show it.
"""
from __future__ import annotations

import datetime as dt
import json
import os
import sys
import time
import urllib.error
import urllib.parse
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from content.metrics import EARLIEST  # noqa: E402
from content.series import SERIES  # noqa: E402

API = "https://api.stlouisfed.org/fred/"
DATA_DIR = Path(os.environ.get("DATA_DIR", ROOT / "data"))
DATA_FILE = DATA_DIR / "fred.json"
STATUS_FILE = DATA_DIR / "status.json"
PAUSE = 0.6  # seconds between calls; FRED allows 120 requests a minute


def now_utc() -> str:
    return dt.datetime.now(dt.timezone.utc).replace(microsecond=0).isoformat()


class Fred:
    def __init__(self, key: str):
        self.key = key

    def get(self, path: str, **params) -> dict:
        params.update(api_key=self.key, file_type="json")
        url = API + path + "?" + urllib.parse.urlencode(params)
        last = None
        for attempt in range(4):
            try:
                time.sleep(PAUSE)
                with urllib.request.urlopen(url, timeout=60) as r:
                    return json.load(r)
            except urllib.error.HTTPError as e:
                body = e.read().decode("utf-8", "replace")[:300]
                last = f"HTTP {e.code}: {body}"
                if e.code in (400, 404):  # bad series id etc.: retrying won't help
                    break
            except Exception as e:  # network errors, timeouts, bad JSON
                last = f"{type(e).__name__}: {e}"
            time.sleep(2 ** attempt * 3)
        raise RuntimeError(self.scrub(last or "unknown error"))

    def scrub(self, text: str) -> str:
        return text.replace(self.key, "***") if self.key else text


def parse_obs(raw: list[dict], today: str) -> list[list]:
    out = []
    for o in raw:
        v = o.get("value")
        if v in (None, "", "."):
            continue  # FRED marks missing observations (e.g., Oct 2025 shutdown) with "."
        if o["date"] > today:
            continue  # some series (e.g., CBO potential GDP) include projections
        out.append([o["date"], float(v)])
    return out


def next_release(fred: Fred, sid: str, today: str, cache: dict) -> dict | None:
    rel = fred.get("series/release", series_id=sid)["releases"][0]
    rid = rel["id"]
    if rid not in cache:
        dates = fred.get(
            "release/dates",
            release_id=rid,
            realtime_start=today,
            realtime_end="9999-12-31",
            include_release_dates_with_no_data="true",
            sort_order="asc",
            limit=20,
        ).get("release_dates", [])
        upcoming = sorted(d["date"] for d in dates if d["date"] > today)
        cache[rid] = {
            "release_id": rid,
            "release_name": rel.get("name"),
            "release_link": rel.get("link"),
            "next_release": upcoming[0] if upcoming else None,
            "upcoming": upcoming[:6],
        }
    return cache[rid]


def main() -> int:
    key = os.environ.get("FRED_API_KEY", "").strip()
    old = json.loads(DATA_FILE.read_text()) if DATA_FILE.exists() else {"series": {}}
    status = json.loads(STATUS_FILE.read_text()) if STATUS_FILE.exists() else {}
    fred_status = status.setdefault("fred", {})
    run_at = now_utc()
    fred_status["last_attempt"] = run_at

    if not key:
        fred_status["failures"] = [{"series": "all FRED series", "what": "setup", "error": "FRED_API_KEY is not set"}]
        DATA_DIR.mkdir(parents=True, exist_ok=True)
        STATUS_FILE.write_text(json.dumps(status, indent=2) + "\n")
        print("FRED_API_KEY is not set; keeping existing data.", file=sys.stderr)
        return 0

    fred = Fred(key)
    today = dt.date.today().isoformat()
    series_out: dict = {}
    failures = []
    release_cache: dict = {}

    for sid, spec in SERIES.items():
        try:
            meta = fred.get("series", series_id=sid)["seriess"][0]
            obs = parse_obs(
                fred.get("series/observations", series_id=sid,
                         observation_start=spec.get("start", EARLIEST))["observations"],
                today,
            )
            if spec.get("keep_days"):
                cutoff = (dt.date.today() - dt.timedelta(days=spec["keep_days"])).isoformat()
                obs = [o for o in obs if o[0] >= cutoff]
            if not obs:
                raise RuntimeError("no observations returned")
            entry = {
                "title": meta.get("title"),
                "units": meta.get("units"),
                "frequency": meta.get("frequency"),
                "seasonal_adjustment": meta.get("seasonal_adjustment"),
                "last_updated": meta.get("last_updated"),
                "fetched_at": run_at,
                "observations": obs,
            }
            try:
                entry["release"] = next_release(fred, sid, today, release_cache)
            except Exception as e:  # keep the series even if the calendar lookup fails
                prev = old["series"].get(sid, {}).get("release")
                if prev:
                    entry["release"] = prev
                failures.append({"series": sid, "what": "release dates", "error": fred.scrub(str(e))})
            series_out[sid] = entry
            print(f"ok   {sid}: {len(obs)} obs, latest {obs[-1][0]}")
        except Exception as e:
            msg = fred.scrub(str(e))
            failures.append({"series": sid, "what": "observations", "error": msg})
            if sid in old["series"]:
                series_out[sid] = old["series"][sid]  # keep last good copy (it carries its own fetched_at)
            print(f"FAIL {sid}: {msg}", file=sys.stderr)

    if any(sid in series_out and series_out[sid].get("fetched_at") == run_at for sid in SERIES):
        fred_status["last_success"] = run_at
    fred_status["failures"] = failures

    DATA_FILE.parent.mkdir(exist_ok=True)
    DATA_FILE.write_text(json.dumps({"source": "FRED, Federal Reserve Bank of St. Louis",
                                     "series": series_out}, separators=(",", ":")) + "\n")
    STATUS_FILE.write_text(json.dumps(status, indent=2) + "\n")
    print(f"{len(SERIES) - len([f for f in failures if f['what'] == 'observations'])}/{len(SERIES)} series updated")
    return 0


if __name__ == "__main__":
    sys.exit(main())
