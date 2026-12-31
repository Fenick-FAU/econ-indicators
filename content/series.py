"""FRED series the page needs.

freq: d (daily), w (weekly), m (monthly), q (quarterly), a (annual) — used for "prior period" and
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
    "SAHMREALTIME": {"freq": "m"},        # Real-time Sahm rule recession indicator, percentage points

    # ---- Phase 2: output
    "A939RX0Q048SBEA": {"freq": "q"},     # Real GDP per capita, chained 2017 dollars, SAAR
    "GDPDEF": {"freq": "q"},              # GDP implicit price deflator, 2017=100, SA
    "GDPPOT": {"freq": "q"},              # CBO real potential GDP, chained 2017 dollars (projections dropped)
    "PCEC": {"freq": "q"},                # Personal consumption expenditures, billions, SAAR
    "GPDI": {"freq": "q"},                # Gross private domestic investment, billions, SAAR
    "GCE": {"freq": "q"},                 # Government consumption expenditures and gross investment, billions, SAAR
    "NETEXP": {"freq": "q"},              # Net exports of goods and services, billions, SAAR
    "OPHNFB": {"freq": "q"},              # Nonfarm business output per hour, 2017=100, SA
    "INDPRO": {"freq": "m"},              # Industrial production index, 2017=100, SA
    "TCU": {"freq": "m"},                 # Capacity utilization, total industry, percent, SA
    # ---- Phase 2: labor
    "U6RATE": {"freq": "m"},              # U-6 rate, SA
    "CIVPART": {"freq": "m"},             # Labor force participation rate, SA
    "EMRATIO": {"freq": "m"},             # Employment-population ratio, SA
    "PAYEMS": {"freq": "m"},              # All employees, total nonfarm, thousands, SA
    "JTSJOL": {"freq": "m"},              # Job openings, total nonfarm, thousands, SA
    "JTSJOR": {"freq": "m"},              # Job openings rate, SA
    "ICSA": {"freq": "w"},                # Initial claims, weekly, SA
    "IC4WSA": {"freq": "w"},              # Initial claims, 4-week moving average, SA
    "CCSA": {"freq": "w"},                # Continued claims (insured unemployment), SA
    "LNU05026645": {"freq": "m"},         # Discouraged workers, thousands, NSA
    "CES0500000003": {"freq": "m"},       # Average hourly earnings, total private, dollars, SA
    "LES1252881600Q": {"freq": "q"},      # Median usual weekly real earnings, 1982-84 CPI dollars, SA
    "LNS14000003": {"freq": "m"},         # Unemployment rate, White
    "LNS14000006": {"freq": "m"},         # Unemployment rate, Black or African American
    "LNS14000009": {"freq": "m"},         # Unemployment rate, Hispanic or Latino
    "LNS14032183": {"freq": "m"},         # Unemployment rate, Asian
    "LNS14000012": {"freq": "m"},         # Unemployment rate, 16-19 years
    "LNS14000001": {"freq": "m"},         # Unemployment rate, men
    "LNS14000002": {"freq": "m"},         # Unemployment rate, women
    # ---- Phase 2: prices
    "CPILFESL": {"freq": "m"},            # CPI-U less food and energy, SA
    "SUUR0000SA0": {"freq": "m"},         # Chained CPI-U (C-CPI-U), NSA, Dec 1999=100
    "PPIFIS": {"freq": "m"},              # PPI final demand, SA
    "APU0000708111": {"freq": "m"},       # Average price: eggs, grade A, large, per dozen
    "APU0000709112": {"freq": "m"},       # Average price: milk, fresh, whole, per gallon
    "APU0000702111": {"freq": "m"},       # Average price: bread, white, pan, per pound
    "APU000074714": {"freq": "m"},        # Average price: gasoline, unleaded regular, per gallon
    "APU000072610": {"freq": "m"},        # Average price: electricity per kWh
    "CSUSHPINSA": {"freq": "m"},          # S&P Cotality Case-Shiller U.S. national home price index, NSA
    "USSTHPI": {"freq": "q"},             # FHFA all-transactions house price index
    "MSPUS": {"freq": "q"},               # Median sales price of houses sold (Census/HUD), NSA
    "CUSR0000SEHA": {"freq": "m"},        # CPI rent of primary residence, SA
    # ---- Phase 2: money, rates and banking
    "M2SL": {"freq": "m"},                # M2, billions, SA
    "M1SL": {"freq": "m"},                # M1, billions, SA
    "BOGMBASE": {"freq": "m"},            # Monetary base, millions, NSA
    "DGS10": {"freq": "d", "keep_days": 400},
    "DGS2": {"freq": "d", "keep_days": 400},
    "DGS3MO": {"freq": "d", "keep_days": 400},
    "GS10": {"freq": "m"},                # 10-year Treasury constant maturity, monthly average
    "GS2": {"freq": "m"},
    "TB3MS": {"freq": "m"},               # 3-month Treasury bill secondary market rate, monthly
    "T10Y2Y": {"freq": "d", "keep_days": 400},
    "T10Y3M": {"freq": "d", "keep_days": 400},
    "T10Y2YM": {"freq": "m"},
    "T10Y3MM": {"freq": "m"},
    "MORTGAGE30US": {"freq": "w"},        # Freddie Mac PMMS 30-year fixed, weekly
    "MORTGAGE15US": {"freq": "w"},
    "TOTLL": {"freq": "w"},               # Loans and leases in bank credit, all commercial banks, weekly, SA
    # ---- Phase 2: international
    "BOPGSTB": {"freq": "m"},             # Trade balance: goods and services, BOP basis, millions, SA
    "IEABC": {"freq": "q"},               # Current account balance, millions, SA
    "DEXUSEU": {"freq": "d", "keep_days": 400},   # US dollars per euro
    "DEXJPUS": {"freq": "d", "keep_days": 400},   # yen per US dollar
    "DEXCHUS": {"freq": "d", "keep_days": 400},   # yuan per US dollar
    "DEXMXUS": {"freq": "d", "keep_days": 400},   # pesos per US dollar
    "EXUSEU": {"freq": "m"}, "EXJPUS": {"freq": "m"}, "EXCHUS": {"freq": "m"}, "EXMXUS": {"freq": "m"},
    "DTWEXBGS": {"freq": "d", "keep_days": 400},  # nominal broad dollar index, daily
    "TWEXBGSMTH": {"freq": "m"},          # nominal broad dollar index, monthly
    "RTWEXBGS": {"freq": "m"},            # real broad dollar index, monthly
    # ---- Phase 2: households
    "MEHOINUSA672N": {"freq": "a"},       # Real median household income, 2024 dollars
    "PPAAUS00000A156NCEN": {"freq": "a"}, # Poverty rate, all ages (SAIPE)
    "GINIALLRF": {"freq": "a"},           # Gini index for households
    "PSAVERT": {"freq": "m"},             # Personal saving rate
    "UMCSENT": {"freq": "m"},             # University of Michigan consumer sentiment
    "RSAFS": {"freq": "m"},               # Advance retail sales: retail and food services, millions, SA
    "RRSFS": {"freq": "m"},               # Advance real retail and food services sales, millions of 1982-84 dollars
    "HOUST": {"freq": "m"},               # Housing starts, thousands of units, SAAR
    "PERMIT": {"freq": "m"},              # Building permits, thousands of units, SAAR
}

# Ratios computed at build time from fetched series (no extra download).
DERIVED = {
    "SHARE_PCEC": {"freq": "q", "ratio": ("PCEC", "GDP"), "scale": 100},
    "SHARE_GPDI": {"freq": "q", "ratio": ("GPDI", "GDP"), "scale": 100},
    "SHARE_GCE": {"freq": "q", "ratio": ("GCE", "GDP"), "scale": 100},
    "SHARE_NETEXP": {"freq": "q", "ratio": ("NETEXP", "GDP"), "scale": 100},
    "OUTPUT_GAP": {"freq": "q", "ratio": ("GDPC1", "GDPPOT"), "scale": 100, "offset": -100},  # % above (+) or below (−) potential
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

ALL_SERIES = {**SERIES, **FISCAL_SERIES, **DERIVED}
