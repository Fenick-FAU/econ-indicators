"""Offline tests. Run: python -m unittest discover tests

The fixture data below are SYNTHETIC (made-up numbers in a temp folder) and exist only to
exercise the code. They are never written to data/ or published.
"""
import datetime as dt
import json
import math
import re
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(ROOT / "scripts"))

import build  # noqa: E402
import compute  # noqa: E402
from content.series import SERIES  # noqa: E402


def months(n, end=dt.date(2026, 11, 1)):
    out, y, m = [], end.year, end.month
    for _ in range(n):
        out.append(dt.date(y, m, 1).isoformat())
        m -= 1
        if m == 0:
            y, m = y - 1, 12
    return out[::-1]


def fixture(tmp: Path, run_at="2026-12-21T15:05:00+00:00", stale=None):
    ser = {}
    for sid, spec in SERIES.items():
        if spec["freq"] == "q":
            dates = [d for d in months(132, dt.date(2026, 7, 1)) if int(d[5:7]) in (1, 4, 7, 10)]
        elif spec["freq"] == "d":
            start = dt.date(2025, 11, 15)
            dates = [(start + dt.timedelta(days=i)).isoformat() for i in range(400)
                     if (start + dt.timedelta(days=i)).weekday() < 5 and start + dt.timedelta(days=i) <= dt.date(2026, 12, 18)]
        else:
            dates = months(132)
        obs = [[d, 100 + i * 0.3 + 2 * math.sin(i / 5)] for i, d in enumerate(dates)]
        if sid == "USREC":
            obs = [[d, 1.0 if "2020-02-01" <= d <= "2020-04-01" else 0.0] for d in dates]
        if sid == "UNRATE":
            obs = [o for o in obs if o[0] != "2025-10-01"]
        if sid in ("DFEDTARL", "DFEDTARU"):
            base = 4.0 if sid == "DFEDTARL" else 4.25
            obs = [[d, base if d >= "2026-12-10" else base - 0.25] for d, _ in obs]
        ser[sid] = {"fetched_at": stale if (stale and sid == "UNRATE") else run_at, "observations": obs,
                    "release": {"release_name": "Test release", "next_release": "2027-01-08"}}
    (tmp / "fred.json").write_text(json.dumps({"series": ser}))
    fails = [{"series": "UNRATE", "what": "observations", "error": "x"}] if stale else []
    (tmp / "status.json").write_text(json.dumps({"fred": {"last_attempt": run_at, "last_success": run_at,
                                                          "failures": fails}}))


class ComputeTests(unittest.TestCase):
    def test_year_ago_monthly_exact(self):
        obs = [["2025-11-01", 1.0], ["2026-10-01", 2.0], ["2026-11-01", 3.0]]
        self.assertEqual(compute.year_ago(obs, "m"), ["2025-11-01", 1.0])

    def test_year_ago_missing_month(self):
        obs = [["2025-09-01", 1.0], ["2026-10-01", 2.0]]
        self.assertIsNone(compute.year_ago(obs, "m"))

    def test_year_ago_daily_nearest_before(self):
        obs = [["2025-12-17", 1.0], ["2025-12-19", 2.0], ["2026-12-18", 3.0]]
        self.assertEqual(compute.year_ago(obs, "d"), ["2025-12-17", 1.0])

    def test_yoy(self):
        obs = [["2025-01-01", 100.0], ["2026-01-01", 103.0]]
        self.assertAlmostEqual(compute.yoy(obs, "m")[0][1], 3.0)

    def test_formats(self):
        self.assertEqual(compute.fmt_value(31234.5, "usd_tril"), "$31.23 trillion")
        self.assertEqual(compute.fmt_change(-0.3, "pp"), "−0.3 pt")
        self.assertEqual(compute.fmt_change(0.0, "pp"), "±0.0 pt")
        self.assertEqual(compute.fmt_change(0.3, "pct"), "+0.3%")
        self.assertEqual(compute.fmt_date("2026-07-01", "q"), "Q3 2026")


def fiscal_fixture(tmp: Path, run_at="2026-12-21T15:05:00+00:00"):
    """SYNTHETIC budget data in the shape fetch_fiscal.py writes."""
    from content.series import FISCAL_SERIES
    ser = {}
    for sid, spec in FISCAL_SERIES.items():
        if spec["freq"] == "fy":
            obs = [[f"{y}-09-30", 10 + (y - 2000) * 0.5] for y in range(2000, 2026)]
        elif spec["freq"] == "m":
            obs = [[d, 30000 + i * 50] for i, d in enumerate(months(120))]
        else:
            obs = [[f"2026-12-{dd:02d}", 40000 + dd] for dd in range(1, 18)]
        ser[sid] = {"fetched_at": run_at, "frequency": spec["freq"], "observations": obs}

    def year(rec, out, complete, date):
        return {"record_date": date, "complete": complete,
                "receipts": [["Individual Income Taxes", rec * 0.6, rec * 0.55],
                             ["Social Insurance and Retirement Receipts", rec * 0.4, rec * 0.38,
                              [["Employment and General Retirement", rec * 0.4, rec * 0.38]]]],
                "outlays": [["Social Security", out * 0.5, out * 0.45], ["Net Interest", out * 0.55, out * 0.5],
                            ["Undistributed Offsetting Receipts", -out * 0.05, -out * 0.04]],
                "totals": {"receipts": rec, "outlays": out},
                "prior_totals": {"receipts": rec * 0.93, "outlays": out * 0.95}}
    sankey = {"2025": year(5000, 7000, True, "2025-09-30"), "2026": year(5400, 7400, True, "2026-09-30"),
              "2027": year(700, 1300, False, "2026-11-30")}
    (tmp / "fiscal.json").write_text(json.dumps({"series": ser, "sankey": sankey, "fetched_at": run_at,
                                                 "mts_next_release": "2027-01-13"}))


class Phase2Tests(unittest.TestCase):
    def test_diff_transform(self):
        self.assertEqual(compute.transform([["2026-01-01", 100.0], ["2026-02-01", 103.0]], "diff", "m"),
                         [["2026-02-01", 3.0]])

    def test_weekly_yoy_uses_nearest_prior_week(self):
        obs = [["2025-12-13", 100.0], ["2026-12-12", 110.0]]
        self.assertAlmostEqual(compute.yoy(obs, "w")[0][1], 10.0)

    def test_formats(self):
        self.assertEqual(compute.fmt_value(-120300, "usd_mil"), "−$120.3 billion")
        self.assertEqual(compute.fmt_value(256, "thous"), "256,000")
        self.assertEqual(compute.fmt_value(0.193, "usd3"), "$0.193")
        self.assertEqual(compute.fmt_change(0.03, "pp", "pct2"), "+0.03 pt")
        self.assertEqual(compute.fmt_change(-15700, "abs", "usd_mil"), "−$15.7 billion")

    def test_derived_share(self):
        data = build.Data({"series": {"PCEC": {"observations": [["2026-07-01", 68.0]]},
                                      "GDP": {"observations": [["2026-07-01", 100.0]]}}}, {})
        self.assertEqual(data.obs("SHARE_PCEC"), [["2026-07-01", 68.0]])

    def test_every_cited_source_exists_and_every_catalog_metric_resolves(self):
        from content.details import DETAILS
        from content.metrics import METRICS, metric_for
        from content.sources import SOURCES
        for sec, spec in DETAILS.items():
            for key in re.findall(r"\[\[([a-z0-9-]+)\]\]", json.dumps(spec)):
                self.assertIn(key, SOURCES, sec)
            for s in (spec.get("chart") or {}).get("series", []):
                metric_for(s["id"], s.get("transform"))  # raises if a chart line has no metric
        self.assertEqual(len(METRICS), len({m["label"] for m in METRICS.values()}))


class FiscalTests(unittest.TestCase):
    def test_fiscal_year_format_and_no_year_ago(self):
        self.assertEqual(compute.fmt_date("2025-09-30", "fy"), "FY 2025")
        self.assertIsNone(compute.year_ago([["2024-09-30", 1], ["2025-09-30", 2]], "fy"))
        self.assertEqual(compute.fmt_value(-1774.7, "usd_tril"), "−$1.77 trillion")

    def test_omb_estimate_rows_are_never_data(self):
        import fetch_fiscal
        self.assertEqual(fetch_fiscal.omb_year("2025"), 2025)
        for cell in ("2026 estimate", "TQ", "1789-1849", None, "Total"):
            self.assertIsNone(fetch_fiscal.omb_year(cell))
        self.assertEqual(fetch_fiscal.fy_end(2025), "2025-09-30")
        self.assertEqual(fetch_fiscal.fy_end(1976), "1976-06-30")

    def test_budget_sections_render(self):
        tmp = Path(tempfile.mkdtemp())
        fixture(tmp)
        fiscal_fixture(tmp)
        out = tmp / "index.html"
        build.build(tmp, out)
        page = out.read_text()
        self.assertIsNone(re.search(r"\[\[[a-z]", page))
        self.assertIn('class="skdata"', page)
        self.assertIn("FY 2027 (Oct–Nov)", page)          # fiscal year to date row
        self.assertIn("same months of FY 2026", page)
        self.assertIn("$2.00 trillion", page)              # FY 2026 deficit = 7400 - 5400
        self.assertIn("Wednesday, Jan 13, 2027", page)     # next MTS from Treasury's calendar
        self.assertIn("Receipts by source, FY 2026", page)


class IntlTests(unittest.TestCase):
    def test_country_section_renders_with_synthetic_data(self):
        from content.intl import INTL
        tmp = Path(tempfile.mkdtemp())
        fixture(tmp)
        d = tmp / "intl"
        d.mkdir()
        (d / "countries.json").write_text(json.dumps({"USA": {"name": "United States", "agg": False},
                                                      "WLD": {"name": "World", "agg": True}}))
        key = next(iter(INTL))
        (d / f"{key}.json").write_text(json.dumps({"name": "Test", "definition": "Synthetic.", "source": "Test source",
                                                    "source_url": "https://example.org", "projection_from": 2026,
                                                    "data": {"USA": [[1990, 1.0], [2031, 2.0]]}}))
        out = tmp / "index.html"
        build.build(tmp, out)
        page = out.read_text()
        self.assertIn('id="country-compare"', page)
        self.assertIn('class="ccindex"', page)
        self.assertTrue((tmp / "intl" / f"{key}.json").exists())
        self.assertTrue((out.parent / "intl" / f"{key}.json").exists())

    def test_rounding_and_unchanged_files(self):
        import fetch_intl
        self.assertEqual(fetch_intl.sig(123456.789), 123500.0)
        self.assertEqual(fetch_intl.sig(0.000123456), 0.0001235)
        f = Path(tempfile.mkdtemp()) / "x.json"
        self.assertTrue(fetch_intl.write_if_changed(f, {"a": 1}))
        self.assertFalse(fetch_intl.write_if_changed(f, {"a": 1}))


class BuildTests(unittest.TestCase):
    def build(self, **kw):
        tmp = Path(tempfile.mkdtemp())
        fixture(tmp, **kw)
        out = tmp / "index.html"
        build.build(tmp, out)
        return out.read_text()

    def test_page_has_all_anchors(self):
        page = self.build()
        ids = set(re.findall(r'\bid="([^"]+)"', page))
        reg = [x.strip() for x in (ROOT / "anchors.txt").read_text().splitlines()
               if x.strip() and not x.startswith("#")]
        self.assertEqual([a for a in reg if a not in ids], [])
        for sec in build.DETAILS:
            for sub in ("numbers", "what", "measured", "course"):
                self.assertIn(f"{sec}-{sub}", ids)

    def test_no_unknown_citations_and_numbers_render(self):
        page = self.build()
        self.assertIsNone(re.search(r"\[\[[a-z]", page))
        self.assertIn("Data updated", page)
        self.assertIn("Next scheduled release", page)
        self.assertIn("4.00% to 4.25%", page)
        self.assertIn("since Dec 10, 2026", page)

    def test_stale_series_is_flagged(self):
        page = self.build(stale="2026-12-18T15:05:00+00:00")
        self.assertIn("could not refresh", page)
        self.assertIn("some data could not be refreshed (UNRATE)", page)

    def test_empty_data_still_builds(self):
        tmp = Path(tempfile.mkdtemp())
        out = tmp / "index.html"
        build.build(tmp, out)
        page = out.read_text()
        self.assertIn("Data updated <strong>not yet</strong>", page)
        self.assertIn('id="cpi-measured"', page)


class FetchTests(unittest.TestCase):
    def test_missing_key_keeps_data(self):
        tmp = Path(tempfile.mkdtemp())
        (tmp / "fred.json").write_text('{"series": {"UNRATE": {"observations": [["2026-11-01", 4.5]]}}}')
        r = subprocess.run([sys.executable, str(ROOT / "scripts" / "fetch_fred.py")],
                           env={"PATH": "/usr/bin:/bin", "DATA_DIR": str(tmp)}, capture_output=True, text=True)
        self.assertEqual(r.returncode, 0)
        self.assertIn("UNRATE", (tmp / "fred.json").read_text())
        status = json.loads((tmp / "status.json").read_text())
        self.assertIn("FRED_API_KEY", status["fred"]["failures"][0]["error"])

    def test_parse_obs_skips_missing_and_future(self):
        import fetch_fred
        raw = [{"date": "2025-10-01", "value": "."}, {"date": "2025-11-01", "value": "4.5"},
               {"date": "2099-01-01", "value": "1"}]
        self.assertEqual(fetch_fred.parse_obs(raw, "2026-12-21"), [["2025-11-01", 4.5]])


if __name__ == "__main__":
    unittest.main()
