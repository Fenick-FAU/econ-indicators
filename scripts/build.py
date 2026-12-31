#!/usr/bin/env python3
"""Build site/index.html from content/ and data/.

Everything is rendered server-side (numbers, charts, text) so the page is fast, works
without JavaScript, and the browser can jump straight to an anchor from a slide link.
"""
from __future__ import annotations

import datetime as dt
import html
import json
import re
import sys
from pathlib import Path
from zoneinfo import ZoneInfo

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(ROOT / "scripts"))

from compute import (MONTHS, change, fmt_axis, fmt_change, fmt_date, fmt_long_date,  # noqa: E402
                     fmt_value, nice_ticks, transform, year_ago, d, shift_years)
from content.catalog import GROUPS, PAGE_SECTIONS  # noqa: E402
from content.details import DETAILS  # noqa: E402
from content.sources import SOURCES  # noqa: E402
from content.series import ALL_SERIES, DERIVED  # noqa: E402
from content.intl import DEFAULT_SELECTED, FEATURED, INTL  # noqa: E402
from content.metrics import EARLIEST, METRICS, REC_START, UNITS, metric_for  # noqa: E402

ET = ZoneInfo("America/New_York")
esc = html.escape


# ---------------------------------------------------------------- data access

class Data:
    def __init__(self, fred: dict, status: dict, fiscal: dict | None = None):
        fiscal = fiscal or {}
        self.series = {**fred.get("series", {}), **fiscal.get("series", {})}
        self.status = status
        self.sankey = fiscal.get("sankey", {})
        self.fiscal = fiscal
        self.intl: dict = {}

    def obs(self, sid: str) -> list:
        spec = DERIVED.get(sid)
        if spec:  # ratio of two fetched series on matching dates, e.g. consumption as a share of GDP
            num, den = (self.obs(x) for x in spec["ratio"])
            dd = dict(den)
            return [[t, v / dd[t] * spec.get("scale", 1) + spec.get("offset", 0)] for t, v in num if dd.get(t)]
        return self.series.get(sid, {}).get("observations", [])

    def entry(self, sid: str) -> dict:
        if sid in DERIVED:
            return self.series.get(DERIVED[sid]["ratio"][0], {})
        return self.series.get(sid, {})


def load_data(data_dir: Path) -> Data:
    def rd(name):
        p = data_dir / name
        return json.loads(p.read_text()) if p.exists() else {}
    return Data(rd("fred.json"), rd("status.json"), rd("fiscal.json"))


def iso_to_et(ts: str) -> str:
    t = dt.datetime.fromisoformat(ts).astimezone(ET)
    return f"{t.strftime('%B')} {t.day}, {t.year}, {t.strftime('%I:%M %p').lstrip('0')} ET"


# ---------------------------------------------------------------- citations

class Cites:
    """Numbers citations per section in order of first use."""

    def __init__(self, sec_id: str):
        self.sec_id = sec_id
        self.order: list[str] = []

    def ref(self, key: str) -> str:
        if key not in SOURCES:
            raise KeyError(f"{self.sec_id}: unknown source key {key!r}")
        if key not in self.order:
            self.order.append(key)
        n = self.order.index(key) + 1
        return (f'<sup class="cite"><a href="#{self.sec_id}-src-{n}" '
                f'aria-label="Source {n}">[{n}]</a></sup>')

    def render(self, text: str) -> str:
        return re.sub(r"\[\[([a-z0-9\-]+)\]\]", lambda m: self.ref(m.group(1)), text)

    def list_html(self) -> str:
        if not self.order:
            return ""
        items = []
        for i, key in enumerate(self.order, 1):
            s = SOURCES[key]
            items.append(
                f'<li id="{self.sec_id}-src-{i}"><a href="{esc(s["url"])}">{esc(s["title"])}</a>'
                f' — {esc(s["publisher"])}. Checked on {esc(s["checked"])}.</li>')
        return ('<div class="sources"><h4>Sources</h4><ol>' + "".join(items) + "</ol></div>")


# ---------------------------------------------------------------- numbers

def row_numbers(row: dict, data: Data) -> dict | None:
    sid = row["series"]
    freq = ALL_SERIES[sid]["freq"]
    obs = transform(data.obs(sid), row.get("transform"), freq)
    if len(obs) < 2:
        return None
    latest, prior = obs[-1], obs[-2]
    ya = year_ago(obs, freq)
    kind = row["change"]
    fc = lambda a, b: fmt_change(change(a, b, kind), kind, row["fmt"])  # noqa: E731
    out = {
        "label": row["label"],
        "value": fmt_value(latest[1], row["fmt"]),
        "date": fmt_date(latest[0], freq),
        "prior": (fc(latest[1], prior[1]), fmt_date(prior[0], freq)) if kind != "none" else None,
        "year": (fc(latest[1], ya[1]), fmt_date(ya[0], freq)) if ya and kind != "none" else None,
        "fetched_at": data.entry(sid).get("fetched_at"),
        "sid": sid,
    }
    if freq in ("a", "fy"):
        out["year"] = None  # for annual data the prior period *is* a year ago
    return out


def range_row(row: dict, data: Data) -> dict | None:
    lo, hi = data.obs(row["lower"]), data.obs(row["upper"])
    if not lo or not hi:
        return None
    lo_v, hi_v = lo[-1][1], hi[-1][1]
    # find when the current range took effect
    since = lo[-1][0]
    for date, v in reversed(lo):
        if v != lo_v:
            break
        since = date
    since_note = f"since {fmt_date(since, 'd')}" if since != lo[0][0] else f"unchanged since at least {fmt_date(since, 'd')}"
    return {"label": row["label"], "value": f"{lo_v:.2f}% to {hi_v:.2f}%",
            "date": fmt_date(lo[-1][0], "d"), "note": since_note,
            "fetched_at": data.entry(row["lower"]).get("fetched_at"), "sid": row["lower"]}


def mts_years(data: Data) -> tuple[str | None, str | None]:
    """(latest complete fiscal year, current partial fiscal year or None) in the MTS Table 9 data."""
    years = sorted(data.sankey, key=int)
    full = [y for y in years if data.sankey[y]["complete"]]
    latest_full = full[-1] if full else None
    partial = years[-1] if years and not data.sankey[years[-1]]["complete"] else None
    return latest_full, partial


def mts_amount(y: dict, what: str, prior: bool = False):
    t = y["prior_totals" if prior else "totals"]
    if what == "deficit":
        if t.get("outlays") is None or t.get("receipts") is None:
            return None
        return t["outlays"] - t["receipts"]
    return t.get(what)


def fytd_span(record_date: str) -> str:
    """'Oct–Nov' for a fiscal year to date ending in November."""
    end = int(record_date[5:7])
    return "Oct" if end == 10 else f"Oct–{MONTHS[end - 1]}"


def mts_rows(row: dict, data: Data) -> list[dict]:
    """Latest full fiscal year vs. the year before, and the current fiscal year to date vs. the same months a year
    earlier, from the Monthly Treasury Statement (Table 9)."""
    full, partial = mts_years(data)
    out, what = [], row["what"]
    fetched = data.fiscal.get("fetched_at")
    for fy, is_partial in ((full, False), (partial, True)):
        if not fy:
            continue
        y = data.sankey[fy]
        cur, pri = mts_amount(y, what), mts_amount(y, what, prior=True)
        if cur is None:
            continue
        label = row["label"] + (", fiscal year to date" if is_partial else "")
        date = f"FY {fy} ({fytd_span(y['record_date'])})" if is_partial else f"FY {fy}"
        prev = f"same months of FY {int(fy) - 1}" if is_partial else f"FY {int(fy) - 1}"
        prior_cell = (fmt_change(change(cur, pri, "pct"), "pct"), prev) if pri else None
        out.append({"label": label, "value": fmt_value(cur, "usd_tril" if abs(cur) >= 1000 else "usd_bil"),
                    "date": date, "prior": prior_cell, "year": None, "fetched_at": fetched, "sid": None,
                    "mts": True})
    return out


def numbers_html(sec_id: str, spec: dict, data: Data, run_at: str | None, cites=None) -> str:
    rows = []
    for r in spec["numbers"]:
        if r.get("type") == "mts":
            rows.extend(mts_rows(r, data) or [None])
        else:
            rows.append(range_row(r, data) if r.get("type") == "range" else row_numbers(r, data))
    if not any(rows):
        return ('<p class="nodata">Current numbers will appear after the next data update '
                '(the page fetches them every weekday).</p>')
    head = rows[0] if rows[0] else next(r for r in rows if r)
    body = []
    for r in rows:
        if not r:
            continue
        if "note" in r:
            prior_cell, year_cell = f'<td colspan="2" data-label="Change">{esc(r["note"])}</td>', ""
        else:
            prior_cell = (f'<td data-label="From prior period">{esc(r["prior"][0])} <span class="vs">vs. {esc(r["prior"][1])}</span></td>'
                          if r["prior"] else '<td data-label="From prior period"><span class="vs">n/a</span></td>')
            year_cell = (f'<td data-label="From a year ago">{esc(r["year"][0])} <span class="vs">vs. {esc(r["year"][1])}</span></td>'
                         if r["year"] else '<td data-label="From a year ago"><span class="vs">n/a</span></td>')
            if not any(x and x.get("year") for x in rows):
                year_cell = ""
        body.append(f'<tr><th scope="row">{esc(r["label"])}</th><td class="num" data-label="Latest">{esc(r["value"])}</td>'
                    f'<td data-label="Period">{esc(r["date"])}</td>{prior_cell}{year_cell}</tr>')
    # stale-data note
    stale = ""
    fetched = [r["fetched_at"] for r in rows if r and r.get("fetched_at")]
    if run_at and fetched and min(fetched) < run_at:
        stale = (f'<p class="stale" role="status">The latest update could not refresh some of these '
                 f'numbers; they are from {esc(iso_to_et(min(fetched)))}.</p>')
    # next release
    rel = data.entry(spec.get("release_series", head["sid"]) or "").get("release") or {}
    nxt = ""
    mts_next = data.fiscal.get("mts_next_release")
    if any(r and r.get("mts") for r in rows) and mts_next:
        nxt = (f'<p class="next"><strong>Next Monthly Treasury Statement:</strong> {esc(fmt_long_date(mts_next))} '
               f'<span class="vs">(per Treasury’s Fiscal Data release calendar)</span></p>')
    elif spec.get("next_text") and cites:
        nxt = f'<p class="next">{cites.render(spec["next_text"])}</p>'
    elif rel.get("next_release"):
        nxt = (f'<p class="next"><strong>Next scheduled release:</strong> '
               f'{esc(fmt_long_date(rel["next_release"]))} '
               f'<span class="vs">({esc(rel.get("release_name") or "")}, per FRED’s release calendar)</span></p>')
    elif rel.get("release_name"):
        nxt = (f'<p class="next"><strong>Next scheduled release:</strong> date not yet posted on FRED’s calendar '
               f'<span class="vs">({esc(rel["release_name"])})</span></p>')
    year_th = '<th scope="col">Change from a year ago</th>' if any(r and r.get("year") for r in rows) else ""
    return f'''<div class="headline"><span class="big">{esc(head["value"])}</span>
<span class="hl-label">{esc(head["label"])}, {esc(head["date"])}</span></div>
<div class="tablewrap"><table class="numbers">
<caption class="sr-only">Latest values and changes</caption>
<thead><tr><th scope="col">Measure</th><th scope="col">Latest</th><th scope="col">Period</th>
<th scope="col">Change from prior period</th>{year_th}</tr></thead>
<tbody>{"".join(body)}</tbody></table></div>{stale}{nxt}'''


# ---------------------------------------------------------------- charts

W, H = 680, 240
ML, MR, MT, MB = 52, 96, 14, 28


def recession_spans(data: Data) -> list[list[str]]:
    spans, start = [], None
    obs = [o for o in data.obs("USREC") if o[0] >= REC_START]
    for date, v in obs:
        if v >= 1 and start is None:
            start = date
        if v < 1 and start is not None:
            spans.append([start, date])
            start = None
    if start is not None:
        spans.append([start, obs[-1][0]])
    return spans


def _month_before(iso: str) -> str:
    x = d(iso)
    return (x.replace(day=1) - dt.timedelta(days=1)).replace(day=1).isoformat()


def recession_table_html(data: Data) -> str:
    """Recession dates as the page's FRED USREC series shows them (peak = month before the first recession month,
    trough = last recession month), with lengths computed from the series."""
    obs = data.obs("USREC")
    if not obs:
        return '<p class="nodata">Recession dates will appear after the next data update.</p>'
    rows, start = [], None
    for date, v in obs:
        if v >= 1 and start is None:
            start = date
        if v < 1 and start is not None:
            rows.append((_month_before(start), _month_before(date), None))
            start = None
    if start is not None:
        rows.append((_month_before(start), None, obs[-1][0]))
    last = rows[-1]
    if last[1]:
        head = (f'<div class="headline"><span class="big">{esc(fmt_date(last[1], "m"))}</span>'
                f'<span class="hl-label">trough of the most recent recession in FRED’s USREC series, which runs through '
                f'{esc(fmt_date(obs[-1][0], "m"))}</span></div>')
    else:
        head = (f'<div class="headline"><span class="big">In recession</span><span class="hl-label">per FRED’s USREC '
                f'series since {esc(fmt_date(last[0], "m"))}</span></div>')
    body = []
    for peak, trough, _ in reversed(rows):
        months = round((d(trough or obs[-1][0]) - d(peak)).days / 30.44)
        body.append(f'<tr><td>{esc(fmt_date(peak, "m"))}</td><td>{esc(fmt_date(trough, "m")) if trough else "ongoing"}</td>'
                    f'<td class="num">{months}</td></tr>')
    return (head + '<div class="tablewrap"><table class="plain"><caption>U.S. recessions since 1929, '
            'from FRED’s USREC series (newest first)</caption><thead><tr><th scope="col">Peak (month before)</th>'
            '<th scope="col">Trough</th><th scope="col">Length (months)</th></tr></thead><tbody>'
            + "".join(body) + '</tbody></table></div><p class="chart-note">Length = months from peak to trough, '
            'computed on this page from the monthly series. Source: FRED, Federal Reserve Bank of St. Louis.</p>')


def metric_obs(key: str, data: Data) -> tuple[list, str]:
    m = METRICS[key]
    freq = ALL_SERIES[m["series"]]["freq"]
    obs = transform(data.obs(m["series"]), m.get("transform"), freq)
    start = m.get("earliest", EARLIEST)
    return [[dd, round(v, 4)] for dd, v in obs if dd >= start], freq


def series_json(data: Data) -> dict:
    """Full history for every metric; loaded by the page only when a reader widens a chart."""
    out = {"rec": recession_spans(data), "units": UNITS, "metrics": {}}
    for k, m in METRICS.items():
        obs, freq = metric_obs(k, data)
        if obs:
            out["metrics"][k] = {"label": m["label"], "short": m["short"], "unit": m["unit"],
                                 "fmt": m["fmt"], "freq": freq, "p": obs}
    return out


def end_label(v: float, fmt: str) -> str:
    """Short end-of-line labels for formats whose full text doesn't fit the right margin."""
    sg, a = ("−" if v < 0 else ""), abs(v)
    if fmt == "usd_mil":
        return f"{sg}${a / 1000:,.1f}B"
    if fmt == "usd_bil":
        return f"{sg}${a:,.1f}B"
    if fmt == "thous" and a >= 1000:
        return f"{sg}{a / 1000:,.2f}M"
    return fmt_value(v, fmt)


DASH = [None, "7 3", "2 3", "10 3 2 3", None, "7 3", "2 3", "10 3 2 3"]


def series_cls(i: int, n: int) -> tuple[str, str]:
    """Indicator charts: 1–2 lines use the s0/s1 styles; 3+ use the categorical c0–c7 palette plus dashes."""
    if n <= 2:
        return f"s{i}", ""
    dash = DASH[i % 8]
    return f"c{i % 8}", (f' stroke-dasharray="{dash}"' if dash else "")


def static_svg(sec_id: str, title: str, lines: list, fmt: str, zero: bool, spans: list, start, end) -> str:
    """No-JavaScript fallback picture of the default 10-year view."""
    vals = [v for _, _, obs in lines for _, v in obs]
    lo, hi = min(vals), max(vals)
    if zero:
        lo = min(lo, 0)
    ticks = nice_ticks(lo, hi)
    y0, y1 = ticks[0], ticks[-1]
    t0, t1 = start.toordinal(), end.toordinal()

    def X(date):
        return ML + (d(date).toordinal() - t0) / (t1 - t0) * (W - ML - MR)

    def Y(v):
        return MT + (1 - (v - y0) / (y1 - y0)) * (H - MT - MB)

    parts = []
    for a, b in spans:
        if d(b) < start:
            continue
        xa, xb = max(X(a), ML), X(b)
        parts.append(f'<rect class="rec" x="{xa:.1f}" y="{MT}" width="{max(xb - xa, 1.5):.1f}" height="{H - MT - MB}"/>')
    for t in ticks:
        y = Y(t)
        parts.append(f'<line class="{"zero" if t == 0 else "grid"}" x1="{ML}" x2="{W - MR}" y1="{y:.1f}" y2="{y:.1f}"/>')
        parts.append(f'<text class="ax" x="{ML - 6}" y="{y + 4:.1f}" text-anchor="end">{esc(fmt_axis(t, fmt))}</text>')
    for yr in range(start.year + 1, end.year + 1, 2):
        parts.append(f'<text class="ax" x="{X(f"{yr}-01-01"):.1f}" y="{H - 8}" text-anchor="middle">{yr}</text>')
    for i, (s, freq, obs) in enumerate(lines):
        pts = " ".join(f"{X(dd):.1f},{Y(v):.1f}" for dd, v in obs)
        cls, dash = series_cls(i, len(lines))
        parts.append(f'<polyline class="ln {cls}" points="{pts}"{dash}/>')
        parts.append(f'<text class="endlab" x="{W - MR + 8}" y="{Y(obs[-1][1]) + 4 + i * 14:.1f}">'
                     f'{esc(end_label(obs[-1][1], fmt))}</text>')
    s0, f0, o0 = lines[0]
    mn, mx = min(o0, key=lambda o: o[1]), max(o0, key=lambda o: o[1])
    desc = (f"Line chart of {s0['label'].lower()} from {fmt_date(o0[0][0], f0)} to {fmt_date(o0[-1][0], f0)}. "
            f"Latest {fmt_value(o0[-1][1], fmt)}; low {fmt_value(mn[1], fmt)} in {fmt_date(mn[0], f0)}; "
            f"high {fmt_value(mx[1], fmt)} in {fmt_date(mx[0], f0)}. Shaded bands mark recessions.")
    return (f'<svg viewBox="0 0 {W} {H}" role="img" aria-labelledby="{sec_id}-ct {sec_id}-cd">'
            f'<title id="{sec_id}-ct">{esc(title)}</title><desc id="{sec_id}-cd">{esc(desc)}</desc>'
            + "".join(parts) + "</svg>")


def range_controls(label: str, years=("5", "10", "20", "max"), default="10") -> str:
    btns = "".join(f'<button type="button" data-y="{y}" aria-pressed="{"true" if y == default else "false"}">'
                   f'{"Max" if y == "max" else y + "Y"}</button>' for y in years)
    return (f'<div class="range js-only" role="group" aria-label="{esc(label)}">{btns}'
            '<label>From <select class="from"></select></label>'
            '<label>to <select class="to"></select></label></div>')


def data_table(lines: list, fmt: str) -> tuple[str, str]:
    s0, f0, o0 = lines[0]
    if len(lines) == 1:
        trs = "".join(f"<tr><td>{fmt_date(dd, f0)}</td><td>{fmt_value(v, fmt)}</td></tr>" for dd, v in reversed(o0))
        thead = f"<tr><th scope='col'>Period</th><th scope='col'>{esc(s0['label'])}</th></tr>"
    else:
        dates = sorted({dd for _, _, o in lines for dd, _ in o}, reverse=True)
        maps = [dict(o) for _, _, o in lines]
        trs = "".join("<tr><td>" + fmt_date(dd, f0) + "</td>" + "".join(
            f"<td>{fmt_value(m[dd], fmt) if dd in m else '—'}</td>" for m in maps) + "</tr>" for dd in dates)
        thead = "<tr><th scope='col'>Period</th>" + "".join(
            f"<th scope='col'>{esc(s['label'])}</th>" for s, _, _ in lines) + "</tr>"
    return thead, trs


def chart_html(sec_id: str, spec: dict, data: Data) -> str:
    c = spec.get("chart")
    if not c:
        return ""
    lines, full_start = [], None
    for s in c["series"]:
        key = metric_for(s["id"], s.get("transform"))
        obs, freq = metric_obs(key, data)
        if obs:
            lines.append(({**s, "key": key}, freq, obs))
            full_start = min(full_start or obs[0][0], obs[0][0])
    if not lines:
        return ""
    end = max(d(o[-1][0]) for _, _, o in lines)
    yrs = 5 if any(f in ("w", "d") for _, f, _ in lines) else 10  # weekly charts: shorter default keeps the page light
    start = shift_years(end, -yrs)
    win = [(s, f, [o for o in obs if d(o[0]) >= start]) for s, f, obs in lines]
    spans = recession_spans(data)
    fmt, title = c["fmt"], c["title"]
    inline = {"fmt": fmt, "zero": bool(c.get("zero")), "end": end.isoformat(), "min": full_start, "def": str(yrs),
              "rec": [sp for sp in spans if sp[1] >= start.isoformat()],
              "series": [{"k": s["key"], "n": s["label"], "f": f, "p": o} for s, f, o in win]}
    legend = ""
    if len(win) > 1:
        legend = '<ul class="legend">' + "".join(
            f'<li><span class="key {series_cls(i, len(win))[0]}{" dashed" if series_cls(i, len(win))[1] else ""}" '
            f'aria-hidden="true"></span>{esc(s["label"])}</li>'
            for i, (s, _, _) in enumerate(win)) + "</ul>"
    thead, trs = data_table(win, fmt)
    payload = json.dumps(inline, separators=(",", ":")).replace("</", "<\\/")
    return f'''<figure class="chart" data-sec="{sec_id}">
<figcaption>{esc(title)} <span class="rangecap">(last {yrs} years)</span></figcaption>
{range_controls("Date range for the " + title + " chart", default=str(yrs))}{legend}
<div class="plot">{static_svg(sec_id, title, win, fmt, bool(c.get("zero")), spans, start, end)}</div>
<script type="application/json" class="cdata">{payload}</script>
<p class="chart-note">{esc(c.get("note", ""))} Shaded: U.S. recessions as dated by NBER. Source: {esc(c.get("source", "FRED"))}.</p>
<details class="datatable"><summary>Chart data as a table</summary><div class="tablewrap">
<table><thead>{thead}</thead><tbody>{trs}</tbody></table></div></details></figure>'''


# ---------------------------------------------------------------- budget (MTS Table 9)

def _fmt_money(v: float) -> str:
    return fmt_value(v, "usd_tril" if abs(v) >= 1000 else "usd_bil")


def breakdown_html(side: str, data: Data) -> str:
    """Table of receipts by source or outlays by function for the latest full fiscal year."""
    full, _ = mts_years(data)
    if not full:
        return ""
    y = data.sankey[full]
    items, total = y[side], y["totals"].get(side)
    if not total:
        return ""
    trs = []
    for name, amt, pri, *_ in sorted(items, key=lambda r: -r[1]):
        chg = fmt_change(change(amt, pri, "pct"), "pct") if pri and pri > 0 and amt > 0 else "—"
        trs.append(f'<tr><th scope="row">{esc(name)}</th><td class="num" data-label="Amount">{_fmt_money(amt)}</td>'
                   f'<td data-label="Share">{amt / total * 100:.1f}%</td>'
                   f'<td data-label="vs. FY {int(full) - 1}">{chg}</td></tr>')
    what = "Receipts by source" if side == "receipts" else "Outlays by budget function"
    first = "Source" if side == "receipts" else "Function"
    note = ("" if side == "receipts" else
            '<p class="chart-note">Negative amounts are offsetting receipts and collections that are subtracted '
            '(see “How it’s measured”).</p>')
    return (f'<div class="tablewrap breakdown"><table class="plain">'
            f'<caption>{what}, FY {full} (Monthly Treasury Statement, Table 9)</caption>'
            f'<thead><tr><th scope="col">{first}</th><th scope="col">Amount</th>'
            f'<th scope="col">Share of total</th><th scope="col">Change from FY {int(full) - 1}</th></tr></thead>'
            f'<tbody>{"".join(trs)}</tbody>'
            f'<tfoot><tr><th scope="row">Total</th><td class="num">{_fmt_money(total)}</td><td>100%</td><td></td></tr>'
            f'</tfoot></table></div>{note}<p><a href="#budget-flow">See it as a flow diagram</a></p>')


def sankey_html(data: Data) -> str:
    full, _ = mts_years(data)
    if not full:
        return '<p class="nodata">The budget flow will appear after the next data update.</p>'
    years = {fy: {k: y[k] for k in ("record_date", "complete", "receipts", "outlays", "totals")}
             for fy, y in data.sankey.items()}
    payload = json.dumps({"years": years, "default": full}, separators=(",", ":")).replace("</", "<\\/")
    y = data.sankey[full]
    rec, out = y["totals"]["receipts"], y["totals"]["outlays"]
    gap = out - rec
    summary = (f"In FY {full} the federal government took in {_fmt_money(rec)} and spent {_fmt_money(out)}; "
               + (f"the {_fmt_money(gap)} difference was the deficit." if gap > 0 else
                  f"the {_fmt_money(-gap)} difference was a surplus."))

    def rows(side):
        return "".join(f"<tr><th scope='row'>{esc(n)}</th><td class='num'>{_fmt_money(a)}</td></tr>"
                       for n, a, *_ in sorted(y[side], key=lambda r: -r[1]))
    return (f'<p class="sk-summary">{esc(summary)}</p>'
            '<figure class="sankey" aria-labelledby="sk-cap">'
            f'<figcaption id="sk-cap">Federal receipts and outlays, <span class="sk-year">FY {full}</span></figcaption>'
            '<div class="sk-controls js-only"><label>Fiscal year <select class="sk-fy"></select></label>'
            '<div class="range" role="group" aria-label="Show amounts as">'
            '<button type="button" data-mode="usd" aria-pressed="true">Dollars</button>'
            '<button type="button" data-mode="per100" aria-pressed="false">Per $100 spent</button></div></div>'
            '<div class="sk-plot"></div>'
            f'<script type="application/json" class="skdata">{payload}</script>'
            '<p class="chart-note">Hover over or tap a flow for details. Left: receipts by source. Right: outlays by '
            'budget function; smaller functions and negative lines (such as offsetting receipts) are combined in '
            '“All other functions (net)”. The deficit is outlays minus receipts. Source: U.S. Treasury, Monthly '
            'Treasury Statement, Table 9.</p>'
            f'<details class="datatable"><summary>Data as tables (FY {full})</summary><div class="tablewrap sk-tables">'
            f'<table class="plain"><caption>Receipts by source</caption><tbody>{rows("receipts")}</tbody></table>'
            f'<table class="plain"><caption>Outlays by budget function</caption><tbody>{rows("outlays")}</tbody></table>'
            '</div></details></figure>')


# ---------------------------------------------------------------- country comparison

def intl_index(data_dir: Path) -> dict:
    """Small index the page loads first: dataset list with coverage, countries, featured list."""
    d = data_dir / "intl"
    cfile = d / "countries.json"
    if not cfile.exists():
        return {}
    countries = json.loads(cfile.read_text())
    sets = {}
    for key, spec in INTL.items():
        f = d / f"{key}.json"
        if not f.exists():
            continue
        ds = json.loads(f.read_text())
        years = [p[0] for pts in ds["data"].values() for p in pts]
        sets[key] = {"short": spec["short"], "name": ds["name"], "topic": spec["topic"], "unit": spec["unit"],
                     "fmt": spec["fmt"], "src": spec["src"], "first": min(years), "last": max(years),
                     "n": len(ds["data"]), "proj": ds.get("projection_from"), "own": bool(spec.get("own_scale"))}
    return {"sets": sets, "countries": countries, "featured": FEATURED, "default": DEFAULT_SELECTED}


def copy_intl(data_dir: Path, site: Path) -> None:
    src = data_dir / "intl"
    if not src.exists():
        return
    dst = site / "intl"
    dst.mkdir(parents=True, exist_ok=True)
    for f in src.glob("*.json"):
        (dst / f.name).write_text(f.read_text())


def country_compare_html(idx: dict) -> str:
    if not idx.get("sets"):
        return ('<section id="country-compare" class="pagesec" aria-labelledby="country-compare-h">'
                '<h2 id="country-compare-h">Compare countries</h2>'
                '<p class="soon">Country data will appear after the next data update. The link to this section is '
                'permanent.</p></section>')
    groups: dict[str, list] = {}
    for key, s in idx["sets"].items():
        groups.setdefault(s["topic"], []).append((key, s))
    opts = "".join(
        f'<optgroup label="{esc(t)}">' + "".join(
            f'<option value="{k}">{esc(s["short"])} ({s["first"]}–{s["last"]})</option>' for k, s in items)
        + "</optgroup>" for t, items in groups.items())
    n_sets, n_c = len(idx["sets"]), max(s["n"] for s in idx["sets"].values())
    payload = json.dumps(idx, separators=(",", ":")).replace("</", "<\\/")
    return f'''<section id="country-compare" class="pagesec" aria-labelledby="country-compare-h">
<h2 id="country-compare-h">Compare countries</h2>
<p>{n_sets} measures for up to {n_c} countries and groups, many going back to 1960 (and IMF historical government
finance data to the 1800s), from the World Bank and the International Monetary Fund. Pick a measure, then the
countries. Each measure shows its producer’s own definition. IMF forecasts are labeled as projections.</p>
<noscript><p class="soon">The country comparison needs JavaScript.</p></noscript>
<div class="cc js-only">
<div class="cc-controls">
<label class="cc-indlab">Measure <select class="cc-ind">{opts}</select></label>
<div class="cc-countries"><span class="cc-lab" id="cc-sel-lab">Countries (up to 8 highlighted)</span>
<ul class="cc-chips" aria-labelledby="cc-sel-lab"></ul>
<label class="cc-addlab">Add a country or group <input class="cc-add" list="cc-list" placeholder="Type a name…" autocomplete="off"></label>
<datalist id="cc-list"></datalist>
<div class="cc-quick" role="group" aria-label="Quick selections">
<button type="button" data-set="default">Large economies</button><button type="button" data-set="g7">G7</button>
<button type="button" data-set="brics">BRICS</button><button type="button" data-set="americas">Americas</button>
<button type="button" data-set="europe">Europe</button><button type="button" data-set="world">World and groups</button>
<button type="button" data-set="clear">Clear</button></div></div>
<label class="cc-ctxlab"><input type="checkbox" class="cc-ctx" checked> Show the other featured countries in gray</label>
</div>
<p class="cc-msg" role="status" aria-live="polite"></p>
<figure class="chart cc-chart"><figcaption><span class="cc-title"></span> <span class="rangecap"></span></figcaption>
{range_controls("Date range for the country chart", years=("10", "20", "50", "max"), default="50")}
<ul class="legend"></ul><div class="plot"></div>
<p class="chart-note cc-note"></p></figure>
<figure class="cc-bars"><figcaption><span class="cc-bartitle"></span>
<label class="cc-yearlab">Year <select class="cc-year"></select></label></figcaption><div class="cc-barplot"></div></figure>
<details class="datatable cc-tablebox"><summary>Data as a table</summary><div class="tablewrap"><table class="plain cc-table"></table></div></details>
<div class="cc-about"></div>
<p><button type="button" class="copylink">Copy a link to this comparison</button> <span class="copied" role="status"></span></p>
</div>
<script type="application/json" class="ccindex">{payload}</script>
</section>'''


def country_links_html(sec_id: str, idx: dict) -> str:
    sets = [(k, s) for k, s in (idx.get("sets") or {}).items() if INTL[k].get("indicator") == sec_id]
    if not sets:
        return ""
    lis = "".join(f'<li><a href="?ind={k}#country-compare">{esc(s["short"])}</a> '
                  f'<span class="vs">({s["first"]}–{s["last"]}, {s["n"]} countries and groups)</span></li>'
                  for k, s in sets)
    return (f'<div id="{sec_id}-compare" class="block cc-links"><h4>Compare countries</h4>'
            f'<p>Each comparison shows the producer’s own definition and source.</p><ul>{lis}</ul></div>')


def compare_html() -> str:
    topics: dict[str, list] = {}
    for k, m in METRICS.items():
        topics.setdefault(m["topic"], []).append((k, m))
    sets = "".join(
        f'<fieldset><legend>{esc(t)}</legend>' + "".join(
            f'<label><input type="checkbox" name="cmp" value="{k}"> {esc(m["label"])}</label>' for k, m in items)
        + "</fieldset>" for t, items in topics.items())
    return f'''<section id="compare" class="pagesec" aria-labelledby="compare-h"><h2 id="compare-h">Compare indicators</h2>
<p>Tick up to six measures to plot them together. Measures in the same units share one chart; measures in different
units (for example percent and dollars) get their own panel, lined up on the same dates.</p>
<noscript><p class="soon">The comparison tool needs JavaScript.</p></noscript>
<div class="cmp js-only"><div class="cmp-pick">{sets}</div>
<p class="cmp-msg" role="status" aria-live="polite"></p>
<figure class="chart cmpchart"><figcaption><span class="cmp-title">Comparison</span> <span class="rangecap"></span></figcaption>
{range_controls("Date range for the comparison chart")}<ul class="legend"></ul><div class="plot"></div>
<p class="chart-note">Shaded: U.S. recessions as dated by NBER. Sources: FRED; U.S. Treasury (Fiscal Data); OMB Historical Tables. Each indicator’s section names its source.</p>
<details class="datatable"><summary>Comparison data as a table</summary><div class="tablewrap"><table></table></div></details>
</figure>
<p><button type="button" class="copylink">Copy a link to this comparison</button> <span class="copied" role="status"></span></p></div></section>'''


# ---------------------------------------------------------------- sections

def glance_html(g: list, cites: Cites) -> str:
    return '<dl class="glance">' + "".join(
        f"<div><dt>{esc(k)}</dt><dd>{cites.render(v)}</dd></div>" for k, v in g) + "</dl>"


def section_html(sec_id: str, title: str, phase: int, data: Data, run_at: str | None) -> str:
    spec = DETAILS.get(sec_id)
    if not spec:
        return f'''<section id="{sec_id}" class="indicator pending" aria-labelledby="{sec_id}-h">
<h3 id="{sec_id}-h">{esc(title)} <a class="self" href="#{sec_id}" aria-label="Link to this section">#</a></h3>
<p class="soon">This section is being written (build phase {phase}). The link to it is permanent.</p></section>'''
    cites = Cites(sec_id)
    what = spec["what"]
    formula = f'<p class="formula"><strong>Formula:</strong> {cites.render(what["formula"])}</p>' if what.get("formula") else ""
    measured = "".join(
        f'<h4>{esc(h)}</h4>{"".join("<p>" + cites.render(p) + "</p>" for p in paras)}'
        for h, paras in spec["measured"])
    links = "".join(f'<li><a href="{esc(u)}">{esc(t)}</a></li>' for t, u in spec["links"])
    course = "".join(
        "<li>" + (f'<strong>{esc(c["course"])}</strong> — ' if c.get("course") else "") +
        f'<a href="{esc(c["url"])}">{esc(c["book"])}, Chapter {c["chapter"]}: {esc(c["title"])}</a>'
        + (f' — {esc(c["note"])}' if c.get("note") else "") + "</li>" for c in spec["course"])
    pending = ""
    if spec.get("pending"):
        pending = ('<div class="pending-box" role="note"><h4>Still to be added from the producing agency’s documentation</h4>'
                   '<p>These facts are not shown yet because they could not be checked against the agency’s own pages:</p><ul>'
                   + "".join(f"<li>{esc(x)}</li>" for x in spec["pending"]) + "</ul></div>")
    fred_links = " · ".join(
        f'<a href="https://fred.stlouisfed.org/series/{sid}">{sid}</a>' for sid in spec.get("fred", []))
    data_line = (f'<p class="fredlinks">Data on FRED: {fred_links}</p>' if fred_links else "")
    if spec.get("data_links"):
        data_line += ('<p class="fredlinks">Data: ' + " · ".join(
            f'<a href="{esc(u)}">{esc(t)}</a>' for t, u in spec["data_links"]) + "</p>")
    visual = sankey_html(data) if spec.get("sankey") else chart_html(sec_id, spec, data)
    if spec.get("breakdown"):
        visual = breakdown_html(spec["breakdown"], data) + visual
    return f'''<section id="{sec_id}" class="indicator" aria-labelledby="{sec_id}-h">
<h3 id="{sec_id}-h">{esc(title)} <a class="self" href="#{sec_id}" aria-label="Link to this section">#</a></h3>
<div id="{sec_id}-numbers" class="block numbers-block"><h4 class="sr-only">Current numbers</h4>
{recession_table_html(data) if spec.get("recession_table") else numbers_html(sec_id, spec, data, run_at, cites)}{visual}
{data_line}</div>
<div id="{sec_id}-what" class="block what"><h4>What it is</h4>
<p>{cites.render(what["definition"])}</p>{formula}
<p class="why"><strong>Why it matters:</strong> {cites.render(what["why"])}</p></div>
<div class="block glance-block"><h4>How it’s measured, at a glance</h4>{glance_html(spec["glance"], cites)}</div>
<details id="{sec_id}-measured" class="block measured"><summary>How it’s measured: full details</summary>
<div class="panel">{measured}{pending}<h4>Official documentation and schedules</h4><ul>{links}</ul></div></details>
{country_links_html(sec_id, data.intl)}<div id="{sec_id}-course" class="block course"><h4>In the course</h4><ul>{course}</ul></div>
{cites.list_html()}</section>'''


def page_section_html(sec_id: str, title: str, phase: int, data: Data) -> str:
    if sec_id == "about":
        return f'''<section id="about" class="pagesec" aria-labelledby="about-h"><h2 id="about-h">About this page</h2>
<p>Numbers come from <a href="https://fred.stlouisfed.org/">FRED</a>, the free data service of the Federal Reserve
Bank of St. Louis, which republishes official statistics from the agencies named in each section; federal budget
and debt figures come directly from the U.S. Treasury’s <a href="https://fiscaldata.treasury.gov/">Fiscal Data</a>
service and OMB’s <a href="https://www.whitehouse.gov/omb/budget/historical-tables/">Historical Tables</a>. The page
refreshes automatically every weekday at about 10 a.m. Eastern. Agencies revise many of these numbers, so a value
can change after it first appears. If a data source can’t be reached, the page keeps the last good numbers and
says so.</p>
<p>Methodology facts come from each producing agency’s own documentation; every one is cited, with the date it was
checked. Links to sections on this page are permanent.</p></section>'''
    return f'''<section id="{sec_id}" class="pagesec pending" aria-labelledby="{sec_id}-h"><h2 id="{sec_id}-h">{esc(title)}</h2>
<p class="soon">This section is being written (build phase {phase}). The link to it is permanent.</p></section>'''


def status_html(data: Data) -> tuple[str, str | None]:
    f = data.status.get("fred", {})
    run_at = f.get("last_success")
    when = iso_to_et(run_at) if run_at else "not yet"
    note = ""
    fails = (f.get("failures") or []) + (data.status.get("fiscal", {}).get("failures") or [])
    if fails and not f.get("failures"):
        f = data.status["fiscal"]
    if fails:
        items = ", ".join(sorted({x["series"] for x in fails}))
        note = (f'<p class="status-note" role="status">Last update attempt '
                f'{esc(iso_to_et(f["last_attempt"]))}: some data could not be refreshed ({esc(items)}). '
                f'Affected sections show the date of their last good data.</p>')
    return f'<p class="updated">Data updated <strong>{esc(when)}</strong></p>{note}', run_at


def toc_html() -> str:
    cols = []
    for gname, items in GROUPS:
        lis = "".join(
            f'<li><a href="#{i}" data-k="{esc((t + " " + i).lower())}">{esc(t)}</a>'
            + ("" if i in DETAILS else ' <span class="badge">soon</span>') + "</li>"
            for i, t, _ in items)
        cols.append(f'<div class="tocgroup"><h3>{esc(gname)}</h3><ul>{lis}</ul></div>')
    extra = "".join(f'<li><a href="#{i}" data-k="{esc(t.lower())}">{esc(t)}</a></li>' for i, t, _ in PAGE_SECTIONS)
    cols.append(f'<div class="tocgroup"><h3>More</h3><ul>{extra}</ul></div>')
    return "".join(cols)


def build(data_dir: Path = ROOT / "data", out: Path = ROOT / "site" / "index.html") -> Path:
    data = load_data(data_dir)
    data.intl = intl_index(data_dir)
    status, run_at = status_html(data)
    groups = []
    for gname, items in GROUPS:
        gid = "g-" + re.sub(r"[^a-z]+", "-", gname.lower()).strip("-")
        secs = "".join(section_html(i, t, p, data, run_at) for i, t, p in items)
        groups.append(f'<div class="group" aria-labelledby="{gid}"><h2 id="{gid}" class="grouph">{esc(gname)}</h2>{secs}</div>')
    pages = "".join(page_section_html(i, t, p, data) for i, t, p in PAGE_SECTIONS if i not in ("compare", "country-compare"))
    css = (ROOT / "web" / "style.css").read_text()
    js = (ROOT / "web" / "app.js").read_text()
    doc = f'''<!DOCTYPE html>
<html lang="en" class="no-js"><head>
<script>document.documentElement.className="js";</script><meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Economic Indicators</title>
<meta name="description" content="Current U.S. economic indicators with plain-English definitions and how each is measured, for Broward College ECO2013 and ECO2023.">
<meta name="color-scheme" content="light dark">
<style>{css}</style></head>
<body>
<a class="skip" href="#main">Skip to content</a>
<header class="top"><div class="wrap">
<p class="kicker">Broward College · ECO2013 Macroeconomics · ECO2023 Microeconomics</p>
<h1>Economic Indicators</h1>{status}
<div class="search" role="search"><label for="q">Find an indicator</label>
<input id="q" type="search" placeholder="e.g., inflation, jobs, GDP" autocomplete="off">
<a class="cmp-link" href="#compare">Compare indicators</a> <a class="cmp-link" href="#country-compare">Compare countries</a></div>
</div></header>
<nav id="contents" class="toc wrap" aria-label="Table of contents"><h2>Contents</h2>
<p id="q-none" class="soon" hidden>No indicator matches that search.</p>
<div class="tocgrid">{toc_html()}</div></nav>
<main id="main" class="wrap">{compare_html()}{country_compare_html(data.intl)}{"".join(groups)}{pages}</main>
<footer class="wrap foot"><p>Data: FRED, Federal Reserve Bank of St. Louis, and the agencies cited in each section.
This page is not produced by any of those agencies.</p></footer>
<script>{js}</script></body></html>
'''
    out.parent.mkdir(exist_ok=True)
    out.write_text(doc)
    (out.parent / "series.json").write_text(json.dumps(series_json(data), separators=(",", ":")))
    copy_intl(data_dir, out.parent)
    return out


if __name__ == "__main__":
    print(build())
