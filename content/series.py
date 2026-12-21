"""FRED series the page needs.

freq: d (daily), m (monthly), q (quarterly), a (annual) — used for "prior period" and
"year ago" comparisons. keep_days limits how much daily history is stored.
"""

SERIES = {
    # Output and growth
    "GDP": {"freq": "q"},                 # Nominal GDP, billions of dollars, SAAR
    "GDPC1": {"freq": "q"},               # Real GDP, billions of chained 2017 dollars, SAAR
    "A191RL1Q225SBEA": {"freq": "q"},     # Real GDP, percent change from preceding period, SAAR
    # Labor
    "UNRATE": {"freq": "m"},              # Unemployment rate (U-3), SA
    # Prices
    "CPIAUCSL": {"freq": "m"},            # CPI-U all items, SA (1982-84=100)
    "CPIAUCNS": {"freq": "m"},            # CPI-U all items, NSA (BLS bases 12-month changes on NSA)
    "PCEPI": {"freq": "m"},               # PCE price index (2017=100), SA
    "PCEPILFE": {"freq": "m"},            # PCE excluding food and energy (core), SA
    # Money and rates
    "DFF": {"freq": "d", "keep_days": 400},       # Effective federal funds rate, daily
    "FEDFUNDS": {"freq": "m"},                    # Effective federal funds rate, monthly average (chart)
    "DFEDTARL": {"freq": "d", "keep_days": 400},  # FOMC target range, lower limit
    "DFEDTARU": {"freq": "d", "keep_days": 400},  # FOMC target range, upper limit
    # Government
    "GFDEGDQ188S": {"freq": "q"},         # Total public debt as percent of GDP (quarterly; Treasury and BEA via FRED)
    # Business cycle
    "USREC": {"freq": "m", "start": "1929-01-01"},               # NBER-based recession indicator (chart shading)
}


# Budget and debt series written by scripts/fetch_fiscal.py into data/fiscal.json
# (Treasury Fiscal Data API and OMB Historical Tables). Dollar amounts are in billions.
FISCAL_SERIES = {
    "DTP_TOTAL": {"freq": "d"}, "DTP_PUBLIC": {"freq": "d"}, "DTP_INTRAGOV": {"freq": "d"},
    "DTP_TOTAL_M": {"freq": "m"}, "DTP_PUBLIC_M": {"freq": "m"}, "DTP_INTRAGOV_M": {"freq": "m"},
    "HDO_DEBT": {"freq": "fy"},
    "OMB_RECEIPTS": {"freq": "fy"}, "OMB_OUTLAYS": {"freq": "fy"}, "OMB_SURPLUS": {"freq": "fy"},
    "OMB_RECEIPTS_GDP": {"freq": "fy"}, "OMB_OUTLAYS_GDP": {"freq": "fy"}, "OMB_SURPLUS_GDP": {"freq": "fy"},
    "OMB_DEBT_GROSS": {"freq": "fy"}, "OMB_DEBT_PUBLIC": {"freq": "fy"},
    "OMB_DEBT_GROSS_GDP": {"freq": "fy"}, "OMB_DEBT_PUBLIC_GDP": {"freq": "fy"},
}

ALL_SERIES = {**SERIES, **FISCAL_SERIES}
