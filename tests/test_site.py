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
