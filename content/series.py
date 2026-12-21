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
    # Business cycle
    "USREC": {"freq": "m"},               # NBER-based recession indicator (chart shading)
}

# How many years of history to keep (10-year charts plus one extra year for
# year-over-year changes at the start of the chart).
HISTORY_YEARS = 11
