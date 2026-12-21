"""Chartable metrics: what the date-filtered charts and the Compare tool can plot.

The key is used in shareable Compare links (?cmp=key1,key2#compare), so keys are permanent:
never rename or remove one once published (see anchors.txt).
unit decides which metrics can share a y-axis in Compare.
"""

UNITS = {
    "percent": "Percent",
    "usd-tril": "Trillions of dollars",
    "index-1982": "Index, 1982–84 = 100",
    "index-2017": "Index, 2017 = 100",
}

# key: label, short label, FRED series, transform, unit, number format, topic
METRICS = {
    "gdp-nominal": dict(label="Nominal GDP (annual rate)", short="Nominal GDP", series="GDP",
                        unit="usd-tril", fmt="usd_tril", topic="Output and growth"),
    "gdp-real": dict(label="Real GDP (chained 2017 dollars, annual rate)", short="Real GDP", series="GDPC1",
                     unit="usd-tril", fmt="usd_tril", topic="Output and growth"),
    "gdp-growth-quarterly": dict(label="Real GDP growth, quarterly at annual rate", short="GDP growth (qtr, annual rate)",
                                 series="A191RL1Q225SBEA", unit="percent", fmt="pct1", topic="Output and growth"),
    "gdp-growth-annual": dict(label="Real GDP growth over the past year", short="GDP growth (past year)",
                              series="GDPC1", transform="yoy", unit="percent", fmt="pct1", topic="Output and growth"),
    "unemployment-rate": dict(label="Unemployment rate (U-3)", short="Unemployment rate", series="UNRATE",
                              unit="percent", fmt="pct1", topic="Labor"),
    "cpi-inflation": dict(label="CPI inflation (12-month change)", short="CPI inflation", series="CPIAUCNS",
                          transform="yoy", unit="percent", fmt="pct1", topic="Prices"),
    "cpi-index": dict(label="CPI-U index level (1982–84 = 100)", short="CPI index", series="CPIAUCSL",
                      unit="index-1982", fmt="index1", topic="Prices"),
    "pce-inflation": dict(label="PCE inflation (12-month change)", short="PCE inflation", series="PCEPI",
                          transform="yoy", unit="percent", fmt="pct1", topic="Prices"),
    "core-pce-inflation": dict(label="Core PCE inflation (12-month change)", short="Core PCE inflation",
                               series="PCEPILFE", transform="yoy", unit="percent", fmt="pct1", topic="Prices"),
    "pce-index": dict(label="PCE price index level (2017 = 100)", short="PCE index", series="PCEPI",
                      unit="index-2017", fmt="index1", topic="Prices"),
    "fed-funds-rate": dict(label="Effective federal funds rate (monthly average)", short="Fed funds rate",
                           series="FEDFUNDS", unit="percent", fmt="pct2", topic="Money, rates and banking"),
}

# Earliest date kept for any chart (FRED history before this is dropped to keep the page light).
EARLIEST = "1947-01-01"


def metric_for(series: str, transform: str | None) -> str:
    for k, m in METRICS.items():
        if m["series"] == series and m.get("transform") == transform:
            return k
    raise KeyError(f"no metric for {series} {transform}")
