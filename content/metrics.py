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
    "pct-gdp": "Percent of GDP",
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
    # Government (Treasury Fiscal Data and OMB Historical Tables)
    "federal-debt-total": dict(label="Total public debt outstanding (month-end)", short="Total federal debt",
                               series="DTP_TOTAL_M", unit="usd-tril", fmt="usd_tril", topic="Government"),
    "federal-debt-public": dict(label="Federal debt held by the public (month-end)", short="Debt held by public",
                                series="DTP_PUBLIC_M", unit="usd-tril", fmt="usd_tril", topic="Government"),
    "debt-gdp-quarterly": dict(label="Total public debt as % of GDP (quarterly)", short="Debt/GDP (quarterly)",
                               series="GFDEGDQ188S", unit="pct-gdp", fmt="pct1", topic="Government"),
    "debt-gdp-public-fy": dict(label="Debt held by the public as % of GDP (fiscal year)", short="Public debt/GDP",
                               series="OMB_DEBT_PUBLIC_GDP", unit="pct-gdp", fmt="pct1", earliest="1940-01-01", topic="Government"),
    "debt-gdp-gross-fy": dict(label="Gross federal debt as % of GDP (fiscal year)", short="Gross debt/GDP",
                              series="OMB_DEBT_GROSS_GDP", unit="pct-gdp", fmt="pct1", earliest="1940-01-01", topic="Government"),
    "deficit-gdp": dict(label="Federal surplus or deficit (−) as % of GDP", short="Surplus/deficit % GDP",
                        series="OMB_SURPLUS_GDP", unit="pct-gdp", fmt="pct1", earliest="1930-01-01", topic="Government"),
    "receipts-gdp": dict(label="Federal receipts as % of GDP", short="Receipts % GDP",
                         series="OMB_RECEIPTS_GDP", unit="pct-gdp", fmt="pct1", earliest="1930-01-01", topic="Government"),
    "outlays-gdp": dict(label="Federal outlays as % of GDP", short="Outlays % GDP",
                        series="OMB_OUTLAYS_GDP", unit="pct-gdp", fmt="pct1", earliest="1930-01-01", topic="Government"),
    "receipts-usd": dict(label="Federal receipts (fiscal year)", short="Receipts",
                         series="OMB_RECEIPTS", unit="usd-tril", fmt="usd_tril", topic="Government"),
    "outlays-usd": dict(label="Federal outlays (fiscal year)", short="Outlays",
                        series="OMB_OUTLAYS", unit="usd-tril", fmt="usd_tril", topic="Government"),
    "deficit-usd": dict(label="Federal surplus or deficit (−) (fiscal year)", short="Surplus/deficit",
                        series="OMB_SURPLUS", unit="usd-tril", fmt="usd_tril", topic="Government"),
}

# Earliest date kept for any chart (FRED history before this is dropped to keep the page light).
EARLIEST = "1947-01-01"
REC_START = "1929-01-01"  # recession shading reaches back this far (for long fiscal charts)


def metric_for(series: str, transform: str | None) -> str:
    for k, m in METRICS.items():
        if m["series"] == series and m.get("transform") == transform:
            return k
    raise KeyError(f"no metric for {series} {transform}")
