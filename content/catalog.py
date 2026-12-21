"""Every indicator on the page, grouped for the table of contents.

The id is the permanent anchor (see anchors.txt). Titles may change; ids may not.
Indicators without full content yet still get a section, so links to them never break.
"""

GROUPS = [
    ("Output and growth", [
        ("gdp", "GDP (nominal)", 1),
        ("real-gdp", "Real GDP", 1),
        ("gdp-growth", "Real GDP growth rate", 1),
        ("gdp-per-capita", "GDP per capita", 2),
        ("gdp-deflator", "GDP deflator", 2),
        ("potential-gdp", "Potential GDP", 2),
        ("gdp-components", "GDP components (C, I, G, NX)", 2),
        ("productivity", "Labor productivity", 2),
        ("industrial-production", "Industrial production", 2),
    ]),
    ("Labor", [
        ("unemployment-rate", "Unemployment rate (U-3)", 1),
        ("u6", "U-6 underemployment rate", 2),
        ("labor-force-participation", "Labor force participation rate", 2),
        ("employment-population-ratio", "Employment-population ratio", 2),
        ("payroll-jobs", "Payroll jobs", 2),
        ("job-openings", "Job openings (JOLTS)", 2),
        ("jobless-claims", "Initial jobless claims", 2),
        ("discouraged-workers", "Discouraged workers", 2),
        ("wages", "Wages", 2),
        ("real-wages", "Real wages", 2),
        ("unemployment-by-group", "Unemployment by group", 2),
    ]),
    ("Prices", [
        ("cpi", "Consumer Price Index (CPI)", 1),
        ("core-cpi", "Core CPI", 2),
        ("chained-cpi", "Chained CPI", 2),
        ("pce-inflation", "PCE price index (PCE inflation)", 1),
        ("ppi", "Producer Price Index (PPI)", 2),
        ("hicp", "HICP (euro area inflation measure)", 3),
        ("everyday-prices", "Everyday prices: eggs, milk, bread, gas, electricity", 2),
        ("home-prices", "Home prices", 2),
        ("rent", "Rent", 2),
    ]),
    ("Money, rates and banking", [
        ("money-supply", "Money supply (M1, M2)", 2),
        ("monetary-base", "Monetary base", 2),
        ("fed-funds-rate", "Federal funds rate", 1),
        ("policy-rates", "Other central banks' policy rates", 3),
        ("treasury-yields", "Treasury yields", 2),
        ("yield-curve", "Yield curve", 2),
        ("mortgage-rates", "Mortgage rates", 2),
        ("bank-lending", "Bank lending", 2),
    ]),
    ("Government", [
        ("federal-deficit", "Federal deficit", 2),
        ("federal-debt", "Federal debt", 2),
        ("debt-to-gdp", "Debt-to-GDP ratio", 2),
        ("government-spending", "Government spending", 2),
        ("tax-revenue", "Tax revenue", 2),
        ("budget-flow", "Where federal money comes from and goes (budget flow)", 2),
    ]),
    ("International", [
        ("trade-balance", "Trade balance", 2),
        ("current-account", "Current account", 2),
        ("exchange-rates", "Exchange rates", 2),
        ("dollar-index", "Dollar index", 2),
    ]),
    ("Households and confidence", [
        ("median-income", "Median household income", 2),
        ("poverty-rate", "Poverty rate", 2),
        ("inequality", "Income inequality (Gini index)", 2),
        ("personal-saving-rate", "Personal saving rate", 2),
        ("consumer-sentiment", "Consumer sentiment", 2),
        ("retail-sales", "Retail sales", 2),
        ("housing-starts", "Housing starts", 2),
    ]),
    ("Business cycle", [
        ("recessions", "Recessions (NBER dates)", 2),
        ("sahm-rule", "Sahm rule recession indicator", 2),
    ]),
]

PAGE_SECTIONS = [
    ("compare", "Compare indicators", 1),
    ("country-compare", "Compare countries", 3),
    ("release-calendar", "Release calendar", 4),
    ("agencies", "Agencies and organizations", 4),
    ("about", "About this page", 1),
]
