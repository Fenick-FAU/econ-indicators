#!/usr/bin/env python3
"""Fetch federal budget and debt data into data/fiscal.json.

Sources (no API key needed):
  * Treasury Fiscal Data API (Bureau of the Fiscal Service)
      - Monthly Treasury Statement, Table 9: receipts by source and outlays by budget
        function, fiscal year to date (FY2015 onward) -> the budget Sankey
      - Debt to the Penny: total public debt, held by the public, intragovernmental (daily, 1993-)
      - Historical Debt Outstanding: total debt, annual, 1790-
  * OMB Historical Tables (spreadsheets linked from whitehouse.gov):
      - Table 1.1 receipts, outlays, surplus/deficit (millions of dollars)
      - Table 1.2 the same as percentages of GDP
      - Table 7.1 federal debt at the end of the year (dollars and percent of GDP)
    Only actual years are kept. A row OMB labels as an estimate is dropped, so no projection
    can enter the page as data.

Every series is stored like FRED's: {"title","units","frequency","source","observations":[[date, value]]}.
Dollar amounts are stored in billions. Fiscal years are dated by the day they end.
If a source fails, the last good copy is kept and the failure is listed in data/status.json.
"""
from __future__ import annotations

import datetime as dt
import io
import json
import os
import re
import sys
import time
import urllib.error
import urllib.parse
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DATA_DIR = Path(os.environ.get("DATA_DIR", ROOT / "data"))
DATA_FILE = DATA_DIR / "fiscal.json"
STATUS_FILE = DATA_DIR / "status.json"
FD = "https://api.fiscaldata.treasury.gov/services/api/fiscal_service/"
OMB_PAGE = "https://www.whitehouse.gov/omb/budget/historical-tables/"
UA = {"User-Agent": "econ-indicators course page (GitHub Actions)"}


def now_utc() -> str:
    return dt.datetime.now(dt.timezone.utc).replace(microsecond=0).isoformat()


def get(url: str, raw: bool = False):
    last = None
    for attempt in range(4):
        try:
            req = urllib.request.Request(url, headers=UA)
            with urllib.request.urlopen(req, timeout=90) as r:
                body = r.read()
                return body if raw else json.loads(body)
        except urllib.error.HTTPError as e:
            last = f"HTTP {e.code}"
            if e.code in (400, 404):
                break
        except Exception as e:  # network errors, timeouts, bad JSON
            last = f"{type(e).__name__}: {e}"
        time.sleep(2 ** attempt * 3)
    raise RuntimeError(f"{url.split('?')[0]}: {last}")


def fd_all(endpoint: str, **params) -> list[dict]:
    """Every row of a Fiscal Data endpoint (follows pages)."""
    rows, page = [], 1
    while True:
        q = dict(params, **{"page[size]": 10000, "page[number]": page})
        d = get(FD + endpoint + "?" + urllib.parse.urlencode(q))
        rows += d["data"]
        if page >= d["meta"]["total-pages"]:
            return rows
        page += 1


def num(x) -> float | None:
    if x in (None, "", "null"):
        return None
    return float(x)


def series(title, units, freq, source, obs) -> dict:
    return {"title": title, "units": units, "frequency": freq, "source": source,
            "observations": obs, "fetched_at": now_utc()}


def fy_end(year: int) -> str:
    """The day a federal fiscal year ended (OMB Historical Tables introduction; Fiscal Data's
    Historical Debt Outstanding notes): Sept. 30 from FY1977, June 30 from FY1843, Dec. 31 before."""
    if year >= 1977:
        return f"{year}-09-30"
    return f"{year}-06-30" if year >= 1843 else f"{year}-12-31"


# ---------------------------------------------------------------- Treasury

def mts_sankey() -> dict:
    """MTS Table 9 -> for each fiscal year, the last report of that year (September = full year)."""
    rows = fd_all("v1/accounting/mts/mts_table_9")
    by_date: dict[str, list] = {}
    for r in rows:
        by_date.setdefault(r["record_date"], []).append(r)
    years: dict[str, dict] = {}
    for date in sorted(by_date):
        fy = by_date[date][0]["record_fiscal_year"]
        years[fy] = {"record_date": date, "rows": by_date[date]}  # later dates overwrite
    out = {}
    for fy, y in sorted(years.items()):
        rows = sorted(y["rows"], key=lambda r: int(r["print_order_nbr"]))
        section, rec, outl, totals, prior = None, [], [], {}, {}
        heading = None  # a level-2 line with no amount of its own, e.g. "Social Insurance and Retirement Receipts"
        for r in rows:
            desc = r["classification_desc"].strip().rstrip(":")
            level = r["sequence_level_nbr"]
            if level == "1":
                section, heading = ("receipts" if desc.lower().startswith("receipts") else "outlays"), None
                continue
            amt, pri = num(r["current_fytd_rcpt_outly_amt"]), num(r["prior_fytd_rcpt_outly_amt"])
            b = lambda x: round(x / 1e9, 3) if x is not None else None  # noqa: E731
            if r["data_type_cd"] == "T":
                totals[section], prior[section] = b(amt), b(pri)
                continue
            target = rec if section == "receipts" else outl
            if level == "2" and amt is None:
                heading = [desc, 0.0, 0.0, []]
                target.append(heading)
                continue
            if level == "2":
                heading = None
                target.append([desc, b(amt), b(pri)])
            elif heading is not None and amt is not None:  # a part of the heading above it
                heading[3].append([desc, b(amt), b(pri)])
                heading[1] = round(heading[1] + b(amt), 3)
                heading[2] = round(heading[2] + (b(pri) or 0), 3) if heading[2] is not None and pri is not None else None
        month = int(y["record_date"][5:7])
        out[fy] = {"record_date": y["record_date"], "complete": month == 9,
                   "receipts": rec, "outlays": outl, "totals": totals, "prior_totals": prior}
    return out


def debt_to_penny() -> dict:
    rows = fd_all("v2/accounting/od/debt_to_penny", sort="record_date")
    keys = {"DTP_TOTAL": ("tot_pub_debt_out_amt", "Total public debt outstanding"),
            "DTP_PUBLIC": ("debt_held_public_amt", "Debt held by the public"),
            "DTP_INTRAGOV": ("intragov_hold_amt", "Intragovernmental holdings")}
    out = {}
    for sid, (field, title) in keys.items():
        # Fiscal Data shows $0.00, not null, where the breakout was not provided; skip those.
        daily = [[r["record_date"], round(num(r[field]) / 1e9, 3)] for r in rows if num(r[field])]
        monthly: dict[str, list] = {}
        for o in daily:
            monthly[o[0][:7]] = o  # last report of each month
        out[sid] = series(title + " (daily)", "Billions of dollars", "d", "treasury-dtp", daily[-400:])
        # The public/intragovernmental split is yearly 1997-2001, then monthly from 9/30/2001 (Fiscal Data's
        # data dictionary), so the monthly versions of those two start in September 2001.
        first = "1900-01" if sid == "DTP_TOTAL" else "2001-09"
        out[sid + "_M"] = series(title + " (last report of each month)", "Billions of dollars", "m", "treasury-dtp",
                                 [[k + "-01", v[1]] for k, v in sorted(monthly.items()) if k >= first])
        # the month is dated by its first day, like FRED monthly data; the value is the month's last report
    return out


MTS_DATASET = "015-BFS-2014Q1-13"  # Monthly Treasury Statement's id in Fiscal Data's release calendar


def mts_next_release() -> str | None:
    """Next scheduled MTS release date from Fiscal Data's release calendar."""
    today = dt.date.today().isoformat()
    cal = get("https://api.fiscaldata.treasury.gov/services/calendar/release")
    dates = sorted(x["date"] for x in cal if x.get("datasetId") == MTS_DATASET and x["date"] >= today
                   and str(x.get("released")).lower() != "true")
    return dates[0] if dates else None


def historical_debt() -> dict:
    rows = fd_all("v2/accounting/od/debt_outstanding", sort="record_date")
    obs = [[fy_end(int(r["record_fiscal_year"])), round(num(r["debt_outstanding_amt"]) / 1e9, 3)]
           for r in rows if num(r["debt_outstanding_amt"]) is not None]
    return {"HDO_DEBT": series("Historical debt outstanding", "Billions of dollars", "fy", "treasury-hdo", obs)}


# ---------------------------------------------------------------- OMB

def omb_links() -> dict:
    page = get(OMB_PAGE, raw=True).decode("utf-8", "replace")
    links = {}
    for t in ("hist01z1", "hist01z2", "hist07z1"):
        m = re.findall(r'href="(https://www\.whitehouse\.gov/[^"]*/%s_fy(\d{4})\.xlsx)"' % t, page)
        if not m:
            raise RuntimeError(f"OMB historical tables page: no link to {t}")
        links[t] = max(m, key=lambda x: x[1])  # newest budget year
    return links


def omb_rows(url: str) -> list[tuple]:
    import openpyxl  # imported here so the rest of the fetch works without it
    wb = openpyxl.load_workbook(io.BytesIO(get(url, raw=True)), data_only=True, read_only=True)
    return [tuple(r) for r in wb.active.iter_rows(values_only=True)]


def omb_year(cell) -> int | None:
    """A row's fiscal year if the row is an actual year; None for headings, TQ, ranges and estimates."""
    s = str(cell).strip() if cell is not None else ""
    return int(s) if re.fullmatch(r"\d{4}", s) else None  # "2026 estimate" etc. never match


def omb_tables() -> tuple[dict, str]:
    links = omb_links()
    vintage = links["hist01z1"][1]
    out = {}
    cols = {  # table: [(column index, series id, title, units, scale)]
        "hist01z1": [(1, "OMB_RECEIPTS", "Federal receipts", "Billions of dollars", 1e-3),
                     (2, "OMB_OUTLAYS", "Federal outlays", "Billions of dollars", 1e-3),
                     (3, "OMB_SURPLUS", "Federal surplus or deficit (-)", "Billions of dollars", 1e-3)],
        "hist01z2": [(2, "OMB_RECEIPTS_GDP", "Federal receipts as a percent of GDP", "Percent of GDP", 1),
                     (3, "OMB_OUTLAYS_GDP", "Federal outlays as a percent of GDP", "Percent of GDP", 1),
                     (4, "OMB_SURPLUS_GDP", "Federal surplus or deficit (-) as a percent of GDP", "Percent of GDP", 1)],
        "hist07z1": [(1, "OMB_DEBT_GROSS", "Gross federal debt, end of fiscal year", "Billions of dollars", 1e-3),
                     (3, "OMB_DEBT_PUBLIC", "Federal debt held by the public, end of fiscal year", "Billions of dollars", 1e-3),
                     (6, "OMB_DEBT_GROSS_GDP", "Gross federal debt as a percent of GDP", "Percent of GDP", 1),
                     (8, "OMB_DEBT_PUBLIC_GDP", "Federal debt held by the public as a percent of GDP", "Percent of GDP", 1)],
    }
    for table, specs in cols.items():
        rows = omb_rows(links[table][0])
        header = " ".join(str(c) for r in rows[:6] for c in r if c)
        if table == "hist07z1" and "Held by the Public" not in header:
            raise RuntimeError("OMB Table 7.1 layout changed; not updating debt columns")
        for idx, sid, title, units, scale in specs:
            obs = []
            for r in rows:
                y = omb_year(r[0])
                if y is None or idx >= len(r) or not isinstance(r[idx], (int, float)):
                    continue
                obs.append([fy_end(y), round(r[idx] * scale, 3)])
            if not obs:
                raise RuntimeError(f"OMB {table}: no data in column {idx}")
            out[sid] = series(title, units, "fy", "omb-hist", obs)
            out[sid]["url"] = links[table][0]
    return out, vintage


# ---------------------------------------------------------------- main

def main() -> int:
    DATA_DIR.mkdir(parents=True, exist_ok=True)
    old = json.loads(DATA_FILE.read_text()) if DATA_FILE.exists() else {}
    data = {"source": "U.S. Treasury Fiscal Data API; OMB Historical Tables",
            "series": dict(old.get("series", {})), "sankey": old.get("sankey", {}),
            "omb_vintage": old.get("omb_vintage"), "mts_next_release": old.get("mts_next_release")}
    failures = []
    jobs = [("Treasury: Monthly Treasury Statement Table 9", lambda: data.update(sankey=mts_sankey())),
            ("Treasury: Debt to the Penny", lambda: data["series"].update(debt_to_penny())),
            ("Treasury: Historical Debt Outstanding", lambda: data["series"].update(historical_debt()))]

    def omb():
        s, v = omb_tables()
        data["series"].update(s)
        data["omb_vintage"] = v
    jobs.append(("OMB Historical Tables 1.1, 1.2, 7.1", omb))
    jobs.append(("Treasury: release calendar", lambda: data.update(mts_next_release=mts_next_release())))
    for what, job in jobs:
        try:
            job()
            print(f"ok   {what}")
        except Exception as e:
            failures.append({"series": what, "what": "fetch", "error": str(e)[:300]})
            print(f"FAIL {what}: {e}", file=sys.stderr)
    data["fetched_at"] = now_utc()
    DATA_FILE.write_text(json.dumps(data, separators=(",", ":")) + "\n")
    status = json.loads(STATUS_FILE.read_text()) if STATUS_FILE.exists() else {}
    prev = status.get("fiscal", {})
    status["fiscal"] = {"last_attempt": now_utc(),
                        "last_success": now_utc() if not failures else prev.get("last_success"),
                        "failures": failures}
    STATUS_FILE.write_text(json.dumps(status, indent=1) + "\n")
    return 0  # never fail the workflow: the page shows the last good data and a status note


if __name__ == "__main__":
    sys.exit(main())
