"""Country-comparison datasets (World Bank WDI and IMF DataMapper).

The key is permanent: it appears in shareable links (?ind=key&c=USA,JPN#country-compare).
Definitions are NOT written here: scripts/fetch_intl.py stores each producer's own definition text
(World Bank sourceNote / IMF description) with the data, and the page shows it verbatim with a link.

src: "wb" (World Bank World Development Indicators) or "imf" (IMF DataMapper).
note: a definitional caution shown next to the comparison (only facts from the producer's metadata).
"""

WB = "wb"
IMF = "imf"

INTL = {
    # ---- Output and growth
    "gdp-growth": dict(src=WB, code="NY.GDP.MKTP.KD.ZG", short="Real GDP growth", unit="percent", fmt="pct1",
                       topic="Output and growth", indicator="gdp-growth"),
    "gdp-growth-weo": dict(src=IMF, code="NGDP_RPCH", short="Real GDP growth (IMF, with projections)", unit="percent",
                           fmt="pct1", topic="Output and growth", indicator="gdp-growth"),
    "gdp-per-capita": dict(src=WB, code="NY.GDP.PCAP.KD", short="GDP per person (constant 2015 US$)", unit="usd",
                           fmt="usd0", topic="Output and growth", indicator="gdp-per-capita"),
    "gdp-per-capita-ppp": dict(src=WB, code="NY.GDP.PCAP.PP.KD", short="GDP per person, PPP (constant 2021 intl $)",
                               unit="usd", fmt="usd0", topic="Output and growth", indicator="gdp-per-capita"),
    "gdp-usd": dict(src=WB, code="NY.GDP.MKTP.CD", short="GDP (current US$)", unit="usd", fmt="usd_big",
                    topic="Output and growth", indicator="gdp"),
    "investment-share": dict(src=WB, code="NE.GDI.TOTL.ZS", short="Investment (gross capital formation), % of GDP",
                             unit="pct-gdp", fmt="pct1", topic="Output and growth", indicator="gdp-components"),
    "saving-rate": dict(src=WB, code="NY.GNS.ICTR.ZS", short="Gross saving, % of GDP", unit="pct-gdp", fmt="pct1",
                        topic="Output and growth", indicator=None),
    # ---- Prices
    "inflation-cpi": dict(src=WB, code="FP.CPI.TOTL.ZG", short="Inflation, consumer prices", unit="percent",
                          fmt="pct1", topic="Prices", indicator="cpi"),
    "inflation-weo": dict(src=IMF, code="PCPIPCH", short="Inflation, average consumer prices (IMF, with projections)",
                          unit="percent", fmt="pct1", topic="Prices", indicator="cpi"),
    "inflation-deflator": dict(src=WB, code="NY.GDP.DEFL.KD.ZG", short="Inflation, GDP deflator", unit="percent",
                               fmt="pct1", topic="Prices", indicator="gdp-deflator"),
    # ---- Labor
    "unemployment-national": dict(src=WB, code="SL.UEM.TOTL.NE.ZS", short="Unemployment rate (national definitions)",
                                  unit="percent", fmt="pct1", topic="Labor", indicator="unemployment-rate"),
    "unemployment-ilo": dict(src=WB, code="SL.UEM.TOTL.ZS", short="Unemployment rate (ILO modeled estimate)",
                             unit="percent", fmt="pct1", topic="Labor", indicator="unemployment-rate"),
    "unemployment-weo": dict(src=IMF, code="LUR", short="Unemployment rate (IMF, with projections)", unit="percent",
                             fmt="pct1", topic="Labor", indicator="unemployment-rate"),
    "participation-ilo": dict(src=WB, code="SL.TLF.CACT.ZS", short="Labor force participation, ages 15+ (ILO modeled)",
                              unit="percent", fmt="pct1", topic="Labor", indicator="labor-force-participation"),
    # ---- Government
    "gov-debt-weo": dict(src=IMF, code="GGXWDG_NGDP", short="General government gross debt, % of GDP (IMF, with projections)",
                         unit="pct-gdp", fmt="pct1", topic="Government", indicator="debt-to-gdp"),
    "gov-debt-history": dict(src=IMF, code="d", short="Gross public debt, % of GDP (IMF historical, from 1800)",
                             unit="pct-gdp", fmt="pct1", topic="Government", indicator="debt-to-gdp"),
    "gov-balance-weo": dict(src=IMF, code="GGXCNL_NGDP", short="Government net lending/borrowing, % of GDP (IMF, with projections)",
                            unit="pct-gdp", fmt="pct1", topic="Government", indicator="federal-deficit"),
    "gov-revenue-history": dict(src=IMF, code="rev", short="Government revenue, % of GDP (IMF historical)",
                                unit="pct-gdp", fmt="pct1", topic="Government", indicator="tax-revenue"),
    "gov-spending-history": dict(src=IMF, code="exp", short="Government expenditure, % of GDP (IMF historical)",
                                 unit="pct-gdp", fmt="pct1", topic="Government", indicator="government-spending"),
    "tax-revenue": dict(src=WB, code="GC.TAX.TOTL.GD.ZS", short="Tax revenue, % of GDP (central government)",
                        unit="pct-gdp", fmt="pct1", topic="Government", indicator="tax-revenue"),
    # ---- International
    "trade-share": dict(src=WB, code="NE.TRD.GNFS.ZS", short="Trade (exports + imports), % of GDP", unit="pct-gdp",
                        fmt="pct1", topic="International", indicator="trade-balance"),
    "current-account": dict(src=WB, code="BN.CAB.XOKA.GD.ZS", short="Current account balance, % of GDP",
                            unit="pct-gdp", fmt="pct1", topic="International", indicator="current-account"),
    "current-account-weo": dict(src=IMF, code="BCA_NGDPD", short="Current account balance, % of GDP (IMF, with projections)",
                                unit="pct-gdp", fmt="pct1", topic="International", indicator="current-account"),
    "exchange-rate": dict(src=WB, code="PA.NUS.FCRF", short="Official exchange rate (local currency per US$)",
                          unit="lcu", fmt="num2", topic="International", indicator="exchange-rates", own_scale=True),
    # ---- Interest rates
    "lending-rate": dict(src=WB, code="FR.INR.LEND", short="Bank lending interest rate", unit="percent", fmt="pct1",
                         topic="Money, rates and banking", indicator="bank-lending"),
    "real-interest-rate": dict(src=WB, code="FR.INR.RINR", short="Real interest rate", unit="percent", fmt="pct1",
                               topic="Money, rates and banking", indicator=None),
    # ---- Living standards
    "population": dict(src=WB, code="SP.POP.TOTL", short="Population", unit="people", fmt="big",
                       topic="Living standards", indicator=None),
    "life-expectancy": dict(src=WB, code="SP.DYN.LE00.IN", short="Life expectancy at birth (years)", unit="years",
                            fmt="num1", topic="Living standards", indicator=None),
    "gini": dict(src=WB, code="SI.POV.GINI", short="Gini index of inequality", unit="index", fmt="num1",
                 topic="Living standards", indicator="inequality"),
    "extreme-poverty": dict(src=WB, code="SI.POV.DDAY", short="Poverty: share living on under $3.00 a day (2021 PPP)",
                            unit="percent", fmt="pct1", topic="Living standards", indicator="poverty-rate"),
}

# Featured in every comparison (project spec). EMU = euro area, WLD = world, OED = OECD members (World Bank codes;
# the IMF's own euro-area and world aggregates are mapped onto EMU and WLD).
FEATURED = ["USA", "CAN", "MEX", "BRA", "ARG", "GBR", "DEU", "FRA", "ITA", "ESP", "EMU", "JPN", "CHN", "IND",
            "KOR", "AUS", "ZAF", "WLD", "OED"]
DEFAULT_SELECTED = ["USA", "CHN", "JPN", "DEU", "IND", "BRA"]

# World Bank aggregates kept alongside countries.
WB_AGGREGATES = {"WLD", "OED", "EMU", "EUU", "HIC", "UMC", "LMC", "LIC", "EAS", "ECS", "LCN", "MEA", "NAC", "SAS", "SSF"}
# IMF group codes mapped to the page's codes (IMF-only groups keep their IMF code).
IMF_GROUPS = {"WEOWORLD": "WLD", "EURO": "EMU", "ADVEC": "ADVEC", "OEMDC": "OEMDC", "MAE": "MAE"}
IMF_GROUP_NAMES = {"ADVEC": "Advanced economies (IMF)", "OEMDC": "Emerging market and developing economies (IMF)",
                   "MAE": "Major advanced economies, G7 (IMF)"}
