"""Official documentation cited on the page. Every methodology fact cites one of these.

checked = the date the page was read and the fact confirmed against it.
"""

C = "2026-12-21"
HB = "https://www.bea.gov/resources/methodologies/nipa-handbook/pdf/"
CPS = "https://www.census.gov/programs-surveys/cps/"

SOURCES = {
    # ---- BEA
    "bea-who": {"title": "Who We Are", "publisher": "U.S. Bureau of Economic Analysis",
                "url": "https://www.bea.gov/about/who-we-are", "checked": C},
    "bea-ch1": {"title": "NIPA Handbook, Chapter 1: Introduction to the NIPAs",
                "publisher": "U.S. Bureau of Economic Analysis", "url": HB + "chapter-01.pdf", "checked": C},
    "bea-ch2": {"title": "NIPA Handbook, Chapter 2: Fundamental Concepts",
                "publisher": "U.S. Bureau of Economic Analysis", "url": HB + "chapter-02.pdf", "checked": C},
    "bea-ch3": {"title": "NIPA Handbook, Chapter 3: Principal Source Data",
                "publisher": "U.S. Bureau of Economic Analysis", "url": HB + "chapter-03.pdf", "checked": C},
    "bea-ch4": {"title": "NIPA Handbook, Chapter 4: Estimating Methods",
                "publisher": "U.S. Bureau of Economic Analysis", "url": HB + "chapter-04.pdf", "checked": C},
    "bea-ch5": {"title": "NIPA Handbook, Chapter 5: Personal Consumption Expenditures",
                "publisher": "U.S. Bureau of Economic Analysis", "url": HB + "chapter-05.pdf", "checked": C},
    "bea-gdp": {"title": "Gross Domestic Product", "publisher": "U.S. Bureau of Economic Analysis",
                "url": "https://www.bea.gov/data/gdp/gross-domestic-product", "checked": C},
    "bea-learn-gdp": {"title": "Learn More About Gross Domestic Product", "publisher": "U.S. Bureau of Economic Analysis",
                      "url": "https://www.bea.gov/resources/learning-center/learn-more-about-gross-domestic-product",
                      "checked": C},
    "bea-primer": {"title": "Measuring the Economy: A Primer on GDP and the National Income and Product Accounts (December 2015)",
                   "publisher": "U.S. Bureau of Economic Analysis",
                   "url": "https://www.bea.gov/sites/default/files/methodologies/nipa_primer.pdf", "checked": C},
    "bea-schedule": {"title": "Release Schedule", "publisher": "U.S. Bureau of Economic Analysis",
                     "url": "https://www.bea.gov/news/schedule", "checked": C},
    "bea-pce": {"title": "Personal Consumption Expenditures Price Index", "publisher": "U.S. Bureau of Economic Analysis",
                "url": "https://www.bea.gov/data/personal-consumption-expenditures-price-index", "checked": C},
    "bea-pio-info": {"title": "Personal Income and Outlays: Additional Information", "publisher": "U.S. Bureau of Economic Analysis",
                     "url": "https://www.bea.gov/news/pio-release-additional-information", "checked": C},
    "bea-pio-oct26": {"title": "Personal Income and Outlays, October 2026 (news release)",
                      "publisher": "U.S. Bureau of Economic Analysis",
                      "url": "https://www.bea.gov/news/2026/personal-income-and-outlays-october-2026", "checked": C},
    "bea-faq521": {"title": "FAQ: How are PCE prices measured?", "publisher": "U.S. Bureau of Economic Analysis",
                   "url": "https://www.bea.gov/help/faq/521", "checked": C},
    "bea-faq83": {"title": "FAQ: PCE price index and core PCE", "publisher": "U.S. Bureau of Economic Analysis",
                  "url": "https://www.bea.gov/help/faq/83", "checked": C},
    "bea-faq555": {"title": "FAQ: How does the PCE price index differ from the CPI?",
                   "publisher": "U.S. Bureau of Economic Analysis", "url": "https://www.bea.gov/help/faq/555", "checked": C},
    "bea-prices": {"title": "What to Know: Prices and Inflation", "publisher": "U.S. Bureau of Economic Analysis",
                   "url": "https://www.bea.gov/resources/learning-center/what-to-know-prices-inflation", "checked": C},
    "bea-recon": {"title": "Reconciliation Between the Consumer Price Index and the Personal Consumption Expenditures Price Index (2007)",
                  "publisher": "U.S. Bureau of Economic Analysis",
                  "url": "https://www.bea.gov/research/papers/2007/reconciliation-between-consumer-price-index-and-personal-consumption",
                  "checked": C},
    "bea-updates": {"title": "Information on Updates to the National and Regional Economic Accounts",
                    "publisher": "U.S. Bureau of Economic Analysis",
                    "url": "https://www.bea.gov/information-updates-national-regional-economic-accounts", "checked": C},
    # ---- Federal Reserve
    "fed-fomc": {"title": "Federal Open Market Committee", "publisher": "Board of Governors of the Federal Reserve System",
                 "url": "https://www.federalreserve.gov/monetarypolicy/fomc.htm", "checked": C},
    "fed-cal": {"title": "Meeting calendars, statements, and minutes", "publisher": "Board of Governors of the Federal Reserve System",
                "url": "https://www.federalreserve.gov/monetarypolicy/fomccalendars.htm", "checked": C},
    "fed-h15": {"title": "H.15 Selected Interest Rates (Daily)", "publisher": "Board of Governors of the Federal Reserve System",
                "url": "https://www.federalreserve.gov/releases/h15/", "checked": C},
    "fed-iorb": {"title": "Interest on Reserve Balances: Frequently Asked Questions",
                 "publisher": "Board of Governors of the Federal Reserve System",
                 "url": "https://www.federalreserve.gov/monetarypolicy/iorb-faqs.htm", "checked": C},
    "fed-onrrp": {"title": "Overnight Reverse Repurchase Agreement Facility",
                  "publisher": "Board of Governors of the Federal Reserve System",
                  "url": "https://www.federalreserve.gov/monetarypolicy/overnight-reverse-repurchase-agreements.htm",
                  "checked": C},
    "fed-stmt-dec26": {"title": "FOMC statement, December 9, 2026", "publisher": "Board of Governors of the Federal Reserve System",
                       "url": "https://www.federalreserve.gov/newsevents/pressreleases/monetary20261209a.htm", "checked": C},
    "fed-impl-dec26": {"title": "Implementation Note, December 9, 2026",
                       "publisher": "Board of Governors of the Federal Reserve System",
                       "url": "https://www.federalreserve.gov/newsevents/pressreleases/monetary20261209a1.htm", "checked": C},
    "fed-faq-2pct": {"title": "FAQ: Why does the Federal Reserve aim for inflation of 2 percent over the longer run?",
                     "publisher": "Board of Governors of the Federal Reserve System",
                     "url": "https://www.federalreserve.gov/faqs/economy_14400.htm", "checked": C},
    "fed-faq-pce": {"title": "FAQ: What is inflation, and how does the Federal Reserve evaluate changes in the rate of inflation?",
                    "publisher": "Board of Governors of the Federal Reserve System",
                    "url": "https://www.federalreserve.gov/faqs/economy_14419.htm", "checked": C},
    "nyfed-effr": {"title": "Effective Federal Funds Rate", "publisher": "Federal Reserve Bank of New York",
                   "url": "https://www.newyorkfed.org/markets/reference-rates/effr", "checked": C},
    "nyfed-ref": {"title": "Additional Information about Reference Rates Administered by the New York Fed",
                  "publisher": "Federal Reserve Bank of New York",
                  "url": "https://www.newyorkfed.org/markets/reference-rates/additional-information-about-reference-rates",
                  "checked": C},
    "nyfed-2015": {"title": "Statement Regarding the Calculation Methodology for the Effective Federal Funds Rate (July 8, 2015)",
                   "publisher": "Federal Reserve Bank of New York",
                   "url": "https://www.newyorkfed.org/markets/opolicy/operating_policy_150708.html", "checked": C},
    # ---- Census Bureau (Current Population Survey)
    "cps-home": {"title": "Current Population Survey (CPS)", "publisher": "U.S. Census Bureau",
                 "url": CPS[:-1] + ".html", "checked": C},
    "cps-meth": {"title": "CPS Methodology", "publisher": "U.S. Census Bureau",
                 "url": CPS + "technical-documentation/methodology.html", "checked": C},
    "cps-defs": {"title": "CPS Subject Definitions", "publisher": "U.S. Census Bureau",
                 "url": CPS + "technical-documentation/subject-definitions.html", "checked": C},
    "cps-sampling": {"title": "CPS Sampling", "publisher": "U.S. Census Bureau",
                     "url": CPS + "technical-documentation/methodology/sampling.html", "checked": C},
    "cps-collect": {"title": "CPS: Collecting Data", "publisher": "U.S. Census Bureau",
                    "url": CPS + "technical-documentation/methodology/collecting-data.html", "checked": C},
    "cps-faq": {"title": "CPS Frequently Asked Questions", "publisher": "U.S. Census Bureau",
                "url": CPS + "about/faqs.html", "checked": C},
    "cps-modern": {"title": "CPS Modernization", "publisher": "U.S. Census Bureau",
                   "url": CPS + "about/modernization.html", "checked": C},
    "cps-nonresp": {"title": "CPS Nonresponse Rates", "publisher": "U.S. Census Bureau",
                    "url": CPS + "technical-documentation/methodology/non-response-rates.html", "checked": C},
    "cps-weight": {"title": "CPS Weighting", "publisher": "U.S. Census Bureau",
                   "url": CPS + "technical-documentation/methodology/weighting.html", "checked": C},
}

FD = "https://fiscaldata.treasury.gov/"
FS = "Bureau of the Fiscal Service, U.S. Department of the Treasury"
OMBP = "Office of Management and Budget"
SOURCES.update({
    # ---- Treasury (Bureau of the Fiscal Service)
    "fd-mts": {"title": "Monthly Treasury Statement (MTS): dataset description and data dictionary", "publisher": FS,
               "url": FD + "datasets/monthly-treasury-statement/", "checked": C},
    "mts-sep25": {"title": "Monthly Treasury Statement, September 2025 (introduction)", "publisher": FS,
                  "url": FD + "static-data/published-reports/mts/MonthlyTreasuryStatement_202509.pdf", "checked": C},
    "mts-nov26": {"title": "Monthly Treasury Statement, November 2026 (explanatory notes and release schedule)",
                  "publisher": FS,
                  "url": FD + "static-data/published-reports/mts/MonthlyTreasuryStatement_202611.pdf", "checked": C},
    "fd-dtp": {"title": "Debt to the Penny: dataset description and data dictionary", "publisher": FS,
               "url": FD + "datasets/debt-to-the-penny/", "checked": C},
    "fd-hdo": {"title": "Historical Debt Outstanding: dataset description", "publisher": FS,
               "url": FD + "datasets/historical-debt-outstanding/", "checked": C},
    "afg-debt": {"title": "America’s Finance Guide: National Debt", "publisher": "U.S. Department of the Treasury",
                 "url": FD + "americas-finance-guide/national-debt/", "checked": C},
    "afg-deficit": {"title": "America’s Finance Guide: National Deficit", "publisher": "U.S. Department of the Treasury",
                    "url": FD + "americas-finance-guide/national-deficit/", "checked": C},
    "afg-spending": {"title": "America’s Finance Guide: Federal Spending", "publisher": "U.S. Department of the Treasury",
                     "url": FD + "americas-finance-guide/federal-spending/", "checked": C},
    # ---- OMB
    "omb-hist": {"title": "Historical Tables", "publisher": OMBP,
                 "url": "https://www.whitehouse.gov/omb/budget/historical-tables/", "checked": C},
    "omb-intro": {"title": "Introduction to the Historical Tables, Budget of the U.S. Government, Fiscal Year 2027",
                  "publisher": OMBP,
                  "url": "https://www.whitehouse.gov/wp-content/uploads/2026/04/hist_intro_fy2027.pdf", "checked": C},
    "omb-about": {"title": "Office of Management and Budget", "publisher": "The White House",
                  "url": "https://www.whitehouse.gov/omb/", "checked": C},
    # ---- FRED series notes
    "fred-gfdegdq": {"title": "Federal Debt: Total Public Debt as Percent of Gross Domestic Product (GFDEGDQ188S)",
                     "publisher": "Federal Reserve Bank of St. Louis (FRED)",
                     "url": "https://fred.stlouisfed.org/series/GFDEGDQ188S", "checked": C},
    "fred-gfdebtn": {"title": "Federal Debt: Total Public Debt (GFDEBTN)",
                     "publisher": "Federal Reserve Bank of St. Louis (FRED)",
                     "url": "https://fred.stlouisfed.org/series/GFDEBTN", "checked": C},
})

# Phase 2 sources (BEA, Federal Reserve, Census Bureau), in sources_p2.py
from content.sources_p2 import SOURCES as _P2_SOURCES  # noqa: E402

for _k, _v in _P2_SOURCES.items():
    assert _k not in SOURCES or SOURCES[_k]["url"] == _v["url"], _k
    SOURCES.setdefault(_k, _v)
from content.details_p2b import SOURCES as _P2B_SOURCES  # noqa: E402

for _k, _v in _P2B_SOURCES.items():
    assert _k not in SOURCES or SOURCES[_k]["url"] == _v["url"], _k
    SOURCES.setdefault(_k, _v)
