"""Number crunching for the page: transforms, comparisons and formatting."""
from __future__ import annotations

import datetime as dt
import math

MONTHS = ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"]


def d(s: str) -> dt.date:
    return dt.date.fromisoformat(s)


def shift_years(day: dt.date, years: int) -> dt.date:
    try:
        return day.replace(year=day.year + years)
    except ValueError:  # Feb 29
        return day.replace(year=day.year + years, day=28)


def year_ago(obs: list, freq: str, idx: int = -1):
    """Observation exactly one year before obs[idx] (same month/quarter); for daily data,
    the last observation on or before that date (within a week). None if missing."""
    date = d(obs[idx][0])
    target = shift_years(date, -1)
    if freq == "fy":
        return None  # for fiscal-year data the prior period *is* a year ago
    if freq == "d":
        best = None
        for o in obs:
            od = d(o[0])
            if od <= target:
                best = o
            else:
                break
        if best and (target - d(best[0])).days <= 7:
            return best
        return None
    t = target.isoformat()
    for o in obs:
        if o[0] == t:
            return o
    return None


def yoy(obs: list, freq: str) -> list:
    """12-month (or 4-quarter) percent change series."""
    by_date = {o[0]: o[1] for o in obs}
    out = []
    for date, v in obs:
        prev = by_date.get(shift_years(d(date), -1).isoformat())
        if freq == "fy" and prev is None:  # FY1977 followed a June-to-June year
            prev = next((v0 for d0, v0 in reversed(obs) if d0 < date and int(d0[:4]) == int(date[:4]) - 1), None)
        if prev:
            out.append([date, (v / prev - 1) * 100])
    return out


def transform(obs: list, how: str | None, freq: str) -> list:
    if not how:
        return obs
    if how == "yoy":
        return yoy(obs, freq)
    raise ValueError(how)


def change(a: float, b: float, kind: str) -> float:
    return a - b if kind == "pp" else (a / b - 1) * 100


def fmt_date(s: str, freq: str) -> str:
    x = d(s)
    if freq == "q":
        return f"Q{(x.month - 1) // 3 + 1} {x.year}"
    if freq == "m":
        return f"{MONTHS[x.month - 1]} {x.year}"
    if freq == "a":
        return str(x.year)
    if freq == "fy":  # federal fiscal year, dated by the day it ends
        return f"FY {x.year}"
    return f"{MONTHS[x.month - 1]} {x.day}, {x.year}"


def fmt_long_date(s: str) -> str:
    x = d(s)
    return f"{x.strftime('%A')}, {MONTHS[x.month - 1]} {x.day}, {x.year}"


def fmt_value(v: float, fmt: str) -> str:
    if v < 0 and (fmt.startswith("pct") or fmt.startswith("usd")):
        return "−" + fmt_value(-v, fmt)
    if fmt == "pct1":
        return f"{v:.1f}%"
    if fmt == "pct2":
        return f"{v:.2f}%"
    if fmt == "usd_tril":  # input in billions
        return f"${v / 1000:,.2f} trillion"
    if fmt == "usd_bil":  # input in billions
        return f"${v:,.1f} billion"
    if fmt == "index1":
        return f"{v:,.1f}"
    if fmt == "index3":
        return f"{v:,.3f}"
    raise ValueError(fmt)


def fmt_axis(v: float, fmt: str) -> str:
    if v < 0:
        return "−" + fmt_axis(-v, fmt)
    if fmt.startswith("pct"):
        return f"{v:g}%"
    if fmt == "usd_tril":
        return f"${v / 1000:g}T"
    if fmt == "usd_bil":
        return f"${v:,g}B"
    return f"{v:g}"


def fmt_change(c: float, kind: str) -> str:
    sign = "+" if c > 0.00001 else ("−" if c < -0.00001 else "±")
    mag = abs(c)
    if kind == "pp":
        return f"{sign}{mag:.2f} pt" if mag and mag < 0.1 else f"{sign}{mag:.1f} pt"
    return f"{sign}{mag:.2f}%" if mag and mag < 0.1 else f"{sign}{mag:.1f}%"


def nice_ticks(lo: float, hi: float, n: int = 5) -> list[float]:
    if hi == lo:
        hi, lo = hi + 1, lo - 1
    raw = (hi - lo) / max(n - 1, 1)
    mag = 10 ** math.floor(math.log10(raw))
    step = next(m * mag for m in (1, 2, 2.5, 5, 10) if m * mag >= raw)
    start = math.floor(lo / step) * step
    ticks = []
    t = start
    while t <= hi + step * 0.5:
        ticks.append(round(t, 10))
        t += step
    if ticks[-1] < hi:
        ticks.append(round(t, 10))
    return ticks
