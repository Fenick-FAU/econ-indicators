"""Full content for indicators that are finished. [[key]] marks a citation (see sources.py).

Rules: every methodology fact carries a citation to the producing agency's own page.
Facts we could not yet confirm go in "pending" and are shown as such, never stated.
"""

MACRO = "https://openstax.org/books/principles-macroeconomics-3e/pages/"
MB = "Principles of Macroeconomics 3e (OpenStax)"


# ECO2013 units, from the OpenStax chapters listed on the title slide of each ECO2013
# unit slide deck (checked 2026-12-21).
ECO2013_UNITS = {
    1: (1, "Basic Economic Concepts"), 2: (1, "Basic Economic Concepts"), 3: (1, "Basic Economic Concepts"),
    6: (2, "Measurement of Economic Performance"), 8: (2, "Measurement of Economic Performance"),
    9: (2, "Measurement of Economic Performance"),
    11: (3, "National Income and Price Level Determination"), 12: (3, "National Income and Price Level Determination"),
    14: (4, "Stabilization Policies"), 15: (4, "Stabilization Policies"), 17: (4, "Stabilization Policies"),
    18: (4, "Stabilization Policies"),
    7: (5, "Long-Term Economic Growth Theories"), 13: (5, "Long-Term Economic Growth Theories"),
    10: (5, "Long-Term Economic Growth Theories"), 16: (5, "Long-Term Economic Growth Theories"),
    21: (5, "Long-Term Economic Growth Theories"),
}


# ECO2023 (micro) units, for OpenStax Principles of Microeconomics chapters. Unit 5 confirmed by the instructor
# on 2026-12-21: "Production, Costs, and Industry Structure", Chapters 7 and 16. Other units to be added with the
# micro sections.
ECO2023_UNITS = {
    7: (5, "Production, Costs, and Industry Structure"),
    16: (5, "Production, Costs, and Industry Structure"),
}


MICRO = "https://openstax.org/books/principles-microeconomics-3e/pages/"
MIB = "Principles of Microeconomics 3e (OpenStax)"


def oxm(ch, title, sec, slug, note=None):
    """A Principles of Microeconomics 3e section (ECO2023)."""
    unit = ECO2023_UNITS.get(ch)
    return {"book": MIB, "chapter": ch, "title": title, "url": MICRO + slug,
            "course": f"ECO2023 Unit {unit[0]}: {unit[1]}" if unit else None,
            "note": f"Section {sec}" + (f": {note}" if note else "")}


def ox(ch, title, sec, slug, note=None):
    unit = ECO2013_UNITS.get(ch)
    return {"book": MB, "chapter": ch, "title": title, "url": MACRO + slug,
            "course": f"ECO2013 Unit {unit[0]}: {unit[1]}" if unit else None,
            "note": f"Section {sec}" + (f": {note}" if note else "")}


# ----------------------------------------------------------------------------- GDP (shared)

GDP_GLANCE = [
    ("Who produces it", "U.S. Bureau of Economic Analysis (BEA), a federal statistical agency in the "
     "Department of Commerce, in its National Income and Product Accounts (NIPAs) [[bea-who]] [[bea-ch1]]"),
    ("Data source", "Compiled from many sources, not one survey: federal agency surveys and administrative "
     "records, plus trade-association and business data [[bea-ch3]]"),
    ("How often", "Quarterly (and annual), with a new estimate released every month [[bea-learn-gdp]]"),
    ("Released", "Advance estimate near the end of the first month after the quarter ends, at 8:30 a.m. [[bea-ch1]]"),
]

GDP_MEASURED = [
    ("Who produces it", [
        "The Bureau of Economic Analysis is an agency of the U.S. Department of Commerce [[bea-who]] that describes "
        "itself as “nonpartisan, nonpolitical, and neutral on policy” [[bea-who]]. GDP is the headline measure of the "
        "National Income and Product Accounts (NIPAs), one of the three major parts of the U.S. national economic "
        "accounts [[bea-ch1]].",
        "GDP is one of the federal government’s designated “principal economic indicators,” which must be prepared and "
        "released under the Office of Management and Budget’s Statistical Policy Directive No. 3 [[bea-ch1]].",
    ]),
    ("Where the data come from", [
        "There is no single GDP survey. BEA builds GDP from data collected by federal agencies, which “provide the "
        "backbone of the estimates,” supplemented by data from trade associations, businesses, international "
        "organizations and other sources [[bea-ch3]].",
        "<strong>Business surveys</strong> from the Census Bureau: manufacturers’ shipments, wholesale and retail trade "
        "surveys, the Quarterly Services Survey, construction spending, the Quarterly Financial Report, and "
        "goods-trade data [[bea-ch3]]. <strong>Price and employment data</strong> from the Bureau of Labor Statistics "
        "(CPI, PPI, import and export prices, and the payroll survey) are used to convert spending into real terms "
        "and to estimate wages [[bea-ch3]].",
        "<strong>Administrative and tax records</strong>: IRS Statistics of Income tax data, the federal budget, and "
        "records from agencies such as Social Security and Medicare/Medicaid [[bea-ch3]]. "
        "<strong>Benchmarks</strong>: the most complete source data are the Census Bureau’s Economic Census, taken "
        "every 5 years [[bea-ch3]].",
        "Where source data are not yet available, early estimates are “generally based on previous trends and "
        "judgment” [[bea-ch1]].",
    ]),
    ("Timing and revisions", [
        "BEA estimates GDP for each quarter and year, but releases new GDP numbers every month [[bea-learn-gdp]]: the "
        "<strong>advance</strong> estimate near the end of the first month after the quarter ends, then the "
        "<strong>second</strong> and <strong>third</strong> estimates near the end of the second and third months "
        "[[bea-ch1]]. Releases are posted by 8:30 a.m. [[bea-ch1]].",
        "<strong>Annual updates</strong> come out each September and generally revise the five previous calendar "
        "years [[bea-ch1]]. <strong>Comprehensive updates</strong>, about every 5 years, can revise data back many "
        "years [[bea-ch1]]; the most recent was in September 2023 [[bea-ch1]].",
        "BEA stresses that “revisions do not reflect errors”; they mainly come from adding more complete source data "
        "[[bea-ch3]]. There is “an implicit tradeoff between timeliness and accuracy” [[bea-ch1]], but early estimates "
        "reliably show whether growth is positive or negative [[bea-ch1]].",
    ]),
    ("Seasonal adjustment, annual rates and chaining", [
        "Quarterly GDP is reported at annual rates [[bea-learn-gdp]] and is seasonally adjusted to remove effects that "
        "recur at about the same time each year; where source data are not already adjusted, BEA uses the Census "
        "Bureau’s X-13 ARIMA software [[bea-ch4]]. Since 2018 BEA also publishes GDP that is not seasonally adjusted "
        "[[bea-ch1]].",
        "Real (inflation-adjusted) GDP is computed with chain-type indexes using a Fisher formula [[bea-ch2]], with "
        "2017 as the reference year [[bea-ch4]]. One result students notice: chained-dollar components do not add up "
        "exactly to chained-dollar GDP [[bea-ch4]].",
    ]),
    ("What’s included and what’s left out", [
        "<strong>Left out:</strong> unpaid household work such as housework, do-it-yourself projects and care of family "
        "members [[bea-ch2]]; illegal activities, which in principle belong in GDP but lack data [[bea-ch2]]; and "
        "intermediate goods, to avoid double counting [[bea-primer]].",
        "<strong>Included even without a market sale:</strong> the rental value of owner-occupied housing, the largest "
        "imputation [[bea-ch2]]; free services banks provide, such as checking accounts [[bea-ch2]]; and some nonmarket "
        "production such as government services [[bea-primer]].",
        "GDP counts production inside the United States, including U.S. plants of foreign companies, and excludes "
        "foreign plants of U.S. companies [[bea-primer]].",
    ]),
    ("Known limitations", [
        "BEA notes that GDP “is not a measure of well-being”: it does not account for poverty, crime or literacy "
        "[[bea-primer]]. Early estimates rest on incomplete data and are revised [[bea-ch1]]. For goods whose prices "
        "fall fast, such as computers, chained-dollar levels overstate their contribution to growth [[bea-ch4]].",
    ]),
    ("International standard", [
        "The NIPAs are “generally consistent” with the United Nations System of National Accounts (SNA), the "
        "international guidelines for national accounts [[bea-ch2]]. BEA took part in the 1993 and 2008 SNA revisions "
        "and adopts SNA guidelines “to the extent feasible” [[bea-ch1]].",
    ]),
]

GDP_LINKS = [
    ("BEA: Gross Domestic Product (latest release and data)", "https://www.bea.gov/data/gdp/gross-domestic-product"),
    ("BEA: NIPA Handbook (methodology)", "https://www.bea.gov/resources/methodologies/nipa-handbook"),
    ("BEA: release schedule", "https://www.bea.gov/news/schedule"),
]

DETAILS = {}

DETAILS["gdp"] = {
    "fred": ["GDP"],
    "numbers": [{"label": "Nominal GDP (seasonally adjusted annual rate)", "series": "GDP",
                 "fmt": "usd_tril", "change": "pct"}],
    "chart": {"title": "Nominal GDP", "fmt": "usd_tril",
              "series": [{"id": "GDP", "label": "Nominal GDP"}],
              "note": "Quarterly, seasonally adjusted annual rate, current dollars."},
    "what": {
        "definition": "Gross domestic product is the market value of the goods, services and structures produced by "
                      "the economy in a given period [[bea-ch2]], counting only final goods and services so nothing "
                      "is counted twice [[bea-gdp]]. “Nominal” (current-dollar) GDP uses the prices of the period "
                      "being measured [[bea-learn-gdp]].",
        "formula": "GDP = Consumption + Investment + Government spending + Exports − Imports, "
                   "or C + I + G + (X − M) [[bea-primer]]",
        "why": "Nominal GDP is the size of the economy in today’s dollars—the total value of everything made here this "
               "year, which is the base for things like the federal debt-to-GDP ratio.",
    },
    "glance": GDP_GLANCE,
    "measured": GDP_MEASURED,
    "links": GDP_LINKS,
    "course": [ox(6, "The Macroeconomic Perspective", "6.1", "6-1-measuring-the-size-of-the-economy-gross-domestic-product",
                  "Measuring the Size of the Economy: Gross Domestic Product")],
}

DETAILS["real-gdp"] = {
    "fred": ["GDPC1"],
    "numbers": [{"label": "Real GDP (chained 2017 dollars, annual rate)", "series": "GDPC1",
                 "fmt": "usd_tril", "change": "pct"}],
    "chart": {"title": "Real GDP", "fmt": "usd_tril",
              "series": [{"id": "GDPC1", "label": "Real GDP"}],
              "note": "Quarterly, seasonally adjusted annual rate, chained 2017 dollars."},
    "what": {
        "definition": "Real GDP is GDP adjusted to remove the effects of inflation over time [[bea-learn-gdp]], so it "
                      "tracks the quantity of goods and services produced rather than their prices. BEA expresses it "
                      "in “chained (2017) dollars” [[bea-ch4]].",
        "formula": "Real GDP is built from chain-type quantity indexes calculated with a Fisher formula [[bea-ch2]]; "
                   "chained-dollar GDP = 2017 nominal GDP × (quantity index ÷ 100) [[bea-ch4]].",
        "why": "When real GDP rises, the economy is producing more—usually meaning more jobs and higher incomes; when it "
               "falls, that’s a sign of recession.",
    },
    "glance": GDP_GLANCE,
    "measured": GDP_MEASURED,
    "links": GDP_LINKS,
    "course": [ox(6, "The Macroeconomic Perspective", "6.2", "6-2-adjusting-nominal-values-to-real-values",
                  "Adjusting Nominal Values to Real Values")],
}

DETAILS["gdp-growth"] = {
    "fred": ["A191RL1Q225SBEA", "GDPC1"],
    "numbers": [
        {"label": "Real GDP growth (quarterly, annual rate)", "series": "A191RL1Q225SBEA", "fmt": "pct1", "change": "pp"},
        {"label": "Real GDP growth over the past year", "series": "GDPC1", "transform": "yoy", "fmt": "pct1", "change": "pp"},
    ],
    "chart": {"title": "Real GDP growth", "fmt": "pct1", "zero": True,
              "series": [{"id": "A191RL1Q225SBEA", "label": "Quarterly, annual rate"},
                         {"id": "GDPC1", "transform": "yoy", "label": "Past 4 quarters"}],
              "note": "Percent change in real GDP. The 2020 pandemic swings are off the usual scale."},
    "what": {
        "definition": "The growth rate is BEA’s featured measure of U.S. economic growth: the percent change in real GDP "
                      "[[bea-ch2]]. Quarterly changes are expressed at annual rates—what growth would be if that "
                      "quarter’s pace continued for a full year [[bea-ch4]].",
        "formula": "Annualized growth = [(Real GDP this quarter ÷ Real GDP last quarter)<sup>4</sup> − 1] × 100 "
                   "(compound annual rate) [[bea-ch4]]",
        "why": "Growth tells you whether the economy is speeding up or slowing down; two numbers to compare it with are "
               "the U.S. long-run average and zero (shrinking output).",
    },
    "glance": GDP_GLANCE,
    "measured": GDP_MEASURED,
    "links": GDP_LINKS,
    "course": [ox(6, "The Macroeconomic Perspective", "6.3", "6-3-tracking-real-gdp-over-time", "Tracking Real GDP over Time")],
}

# ----------------------------------------------------------------------------- Unemployment

DETAILS["unemployment-rate"] = {
    "fred": ["UNRATE"],
    "numbers": [{"label": "Unemployment rate (U-3), seasonally adjusted", "series": "UNRATE", "fmt": "pct1", "change": "pp"}],
    "chart": {"title": "Unemployment rate", "fmt": "pct1", "zero": True,
              "series": [{"id": "UNRATE", "label": "Unemployment rate"}],
              "note": "Monthly, seasonally adjusted. October 2025 is missing: no estimate was published for that month."},
    "what": {
        "definition": "The unemployment rate is the share of the labor force that is unemployed. People are "
                      "<strong>unemployed</strong> if they had no job during the survey’s reference week, were available "
                      "for work, and made specific efforts to find work during the previous 4 weeks; people waiting to "
                      "be recalled from a layoff count even if they weren’t looking [[cps-defs]]. People are "
                      "<strong>employed</strong> if they did any paid work at all (even 1 hour), worked in their own "
                      "business, or had a job they were temporarily away from [[cps-defs]].",
        "formula": "Unemployment rate = Unemployed ÷ Labor force × 100, where the labor force is the employed plus the "
                   "unemployed. <em>(Formula to be cited to BLS documentation; see the note below.)</em>",
        "why": "It’s the most-watched sign of how easy or hard it is to find a job right now.",
    },
    "glance": [
        ("Who produces it", "The Current Population Survey, sponsored jointly by the Census Bureau and the Bureau of "
         "Labor Statistics (BLS) [[cps-home]]; Census interviews households and BLS publishes the labor force "
         "statistics [[cps-meth]]"),
        ("Data source", "Household survey: a probability sample of about 60,000 occupied households [[cps-meth]]"),
        ("How collected", "Personal visits and telephone interviews by Census field representatives [[cps-meth]]"),
        ("Reference period", "The week that includes the 12th of the month [[cps-meth]]; collected monthly [[cps-home]]"),
    ],
    "measured": [
        ("Who produces it", [
            "The Current Population Survey (CPS) is sponsored jointly by the U.S. Census Bureau and the Bureau of Labor "
            "Statistics and is the primary source of U.S. labor force statistics [[cps-home]]. Both are federal "
            "statistical agencies. Census Bureau field representatives conduct the interviews [[cps-meth]], and BLS "
            "publishes the labor force data, for people aged 16 and over [[cps-meth]]. The CPS is a Principal Federal "
            "Economic Indicator [[cps-modern]].",
        ]),
        ("Who is sampled, and how many", [
            "Each month the CPS interviews a probability sample of about 60,000 occupied households [[cps-meth]], drawn "
            "from 824 sample areas [[cps-sampling]]. Strictly, it is a sample of <em>addresses</em>, not of people "
            "[[cps-collect]]. The survey is voluntary [[cps-faq]].",
            "Households follow a <strong>4-8-4 rotation</strong>: in the survey for 4 consecutive months, out for 8, "
            "then back for 4 [[cps-meth]]. As a result, 75% of the sample is the same from one month to the next, and "
            "50% from one year to the next [[cps-nonresp]].",
            "Covered: the civilian noninstitutional population; people in institutions such as prisons and nursing "
            "homes are not interviewed [[cps-defs]] [[cps-meth]]. There is no upper age limit [[cps-meth]].",
        ]),
        ("How people are contacted", [
            "A personal-visit interview is required in a household’s first month in the sample [[cps-collect]]; in "
            "later months about 85% of interviews are by telephone [[cps-collect]]. About 12% of all CPS interviews are "
            "completed at the Census Bureau’s centralized telephone (CATI) centers [[cps-collect]] in Jeffersonville, "
            "Indiana, and Tucson, Arizona [[cps-meth]]. Interviewers use a computer-assisted questionnaire [[cps-faq]].",
            "Just over half of the labor force data come from people answering for themselves; most of the rest come "
            "from another household member answering for them (proxy responses) [[cps-collect]].",
            "<strong>Changing now:</strong> the Census Bureau is testing an internet self-response option, with the "
            "goal of introducing it by 2027 [[cps-modern]]. Field tests ran in 2025 (about 16,000 households) and 2026 "
            "(about 10,000 households); test data were not used in official estimates [[cps-modern]].",
        ]),
        ("Reference period and timing", [
            "Interviews take place during the week that includes the 19th of the month and ask about the prior "
            "week—the week that includes the 12th [[cps-meth]]. In December the schedule moves a week earlier "
            "[[cps-collect]]. Public microdata files usually come out 30–45 days after collection [[cps-faq]].",
            "The next official release date shown above comes from FRED’s copy of the BLS release calendar.",
        ]),
        ("Weighting and population controls", [
            "Survey responses are weighted up to represent the whole population. The weights are adjusted for "
            "nonresponse and so that estimates match independent population totals (“population controls”) "
            "[[cps-weight]].",
        ]),
        ("Known limitations", [
            "<strong>Sampling error:</strong> because it’s a sample, monthly figures have a margin of error. The CPS "
            "is designed so that a change of 0.2 percentage point in the national unemployment rate is statistically "
            "significant at the 90% confidence level [[cps-sampling]].",
            "<strong>Falling response:</strong> the Census Bureau reports response rates averaging around 75% "
            "[[cps-faq]], down from the high 80s ten years ago [[cps-modern]]. People who can’t be contacted are more "
            "likely to be employed than people who refuse [[cps-nonresp]].",
            "<strong>Geography:</strong> reliable monthly estimates exist for the nation, states and a few large metro "
            "areas, not for counties [[cps-faq]].",
            "<strong>The October 2025 gap:</strong> no October 2025 value appears in the data, and the Census Bureau "
            "lists no October 2025 monthly microdata file. The official explanation is a BLS notice still to be cited "
            "here.",
        ]),
    ],
    "pending": [
        "BLS’s definition of the labor force and the unemployment-rate formula",
        "Employment Situation release timing (usually a Friday at 8:30 a.m.) and the time lag",
        "January revisions of seasonally adjusted data, and the seasonal adjustment method",
        "How the U.S. definition lines up with International Labour Organization (ILO) standards",
        "BLS’s notice on the October 2025 lapse in appropriations",
    ],
    "links": [
        ("Census Bureau: CPS methodology", "https://www.census.gov/programs-surveys/cps/technical-documentation/methodology.html"),
        ("Census Bureau: CPS complete technical documentation (incl. Technical Paper 77)",
         "https://www.census.gov/programs-surveys/cps/technical-documentation/complete.html"),
        ("BLS: Current Population Survey home page", "https://www.bls.gov/cps/"),
        ("BLS: release calendar", "https://www.bls.gov/schedule/news_release/"),
    ],
    "course": [ox(8, "Unemployment", "8.1", "8-1-how-economists-define-and-compute-unemployment-rate",
                  "How Economists Define and Compute Unemployment Rate")],
}

# ----------------------------------------------------------------------------- CPI

DETAILS["cpi"] = {
    "fred": ["CPIAUCNS", "CPIAUCSL"],
    "numbers": [
        {"label": "CPI inflation, past 12 months (not seasonally adjusted)", "series": "CPIAUCNS",
         "transform": "yoy", "fmt": "pct1", "change": "pp"},
        {"label": "CPI-U index level, seasonally adjusted (1982–84 = 100)", "series": "CPIAUCSL",
         "fmt": "index3", "change": "pct"},
    ],
    "chart": {"title": "CPI inflation (12-month change)", "fmt": "pct1", "zero": True,
              "series": [{"id": "CPIAUCNS", "transform": "yoy", "label": "CPI inflation"}],
              "note": "Percent change from 12 months earlier in the CPI for All Urban Consumers (CPI-U), all items. "
                      "Gaps mean no index was published for that month."},
    "what": {
        "definition": "The Consumer Price Index measures changes in the prices consumers pay for goods and services; "
                      "its 12-month percent change is the most commonly quoted U.S. inflation rate. "
                      "<em>(Full definition to be cited to BLS documentation; see the note below.)</em>",
        "formula": "Inflation rate = (CPI this month ÷ CPI same month last year − 1) × 100",
        "why": "When the CPI rises faster than your pay, your paycheck buys less.",
    },
    "glance": [
        ("Who produces it", "Bureau of Labor Statistics (to be cited to BLS documentation)"),
        ("Compared with PCE", "The CPI uses a modified Laspeyres formula and covers households’ out-of-pocket "
         "spending; the PCE price index uses a Fisher formula and a broader scope [[bea-faq555]]"),
    ],
    "measured": [
        ("How the CPI differs from the PCE price index (from BEA)", [
            "BEA, which produces the PCE price index, breaks the gap between the two measures into formula, weight, "
            "scope and other effects [[bea-faq555]]. <strong>Formula:</strong> “The PCE price index is based on the "
            "Fisher-Ideal formula, while the CPI is based on a modified Laspeyres formula” [[bea-faq555]]. "
            "<strong>Scope:</strong> PCE covers spending by and on behalf of households, while the CPI covers "
            "households’ out-of-pocket spending [[bea-faq555]]. <strong>Weights:</strong> CPI weights come from a "
            "household survey; PCE weights come from business surveys [[bea-recon]].",
        ]),
    ],
    "pending": [
        "Who produces it: BLS office and CPI program details, and the population covered by the CPI-U",
        "Data collection: number of prices, stores and urban areas; the rent survey; how prices are collected "
        "(in person, phone, web) and any 2025 collection cutbacks",
        "Expenditure weights from the Consumer Expenditure Surveys and how often they are updated",
        "Release timing, revisions (seasonal factors) and seasonal adjustment",
        "Known biases (substitution, quality change, new goods, outlets) and how BLS addresses them",
        "How the CPI compares with the euro area’s HICP",
    ],
    "links": [
        ("BLS: Consumer Price Index home page", "https://www.bls.gov/cpi/"),
        ("BLS: Handbook of Methods, Consumer Price Index", "https://www.bls.gov/opub/hom/cpi/"),
        ("BLS: release calendar", "https://www.bls.gov/schedule/news_release/"),
    ],
    "course": [
        ox(9, "Inflation", "9.1", "9-1-tracking-inflation", "Tracking Inflation"),
        ox(9, "Inflation", "9.2", "9-2-how-to-measure-changes-in-the-cost-of-living",
           "How to Measure Changes in the Cost of Living (CPI biases)"),
    ],
}

# ----------------------------------------------------------------------------- PCE

DETAILS["pce-inflation"] = {
    "fred": ["PCEPI", "PCEPILFE"],
    "numbers": [
        {"label": "PCE inflation, past 12 months", "series": "PCEPI", "transform": "yoy", "fmt": "pct1", "change": "pp"},
        {"label": "Core PCE inflation (excluding food and energy), past 12 months", "series": "PCEPILFE",
         "transform": "yoy", "fmt": "pct1", "change": "pp"},
        {"label": "PCE price index level (2017 = 100)", "series": "PCEPI", "fmt": "index3", "change": "pct"},
    ],
    "chart": {"title": "PCE inflation (12-month change)", "fmt": "pct1", "zero": True,
              "series": [{"id": "PCEPI", "transform": "yoy", "label": "PCE"},
                         {"id": "PCEPILFE", "transform": "yoy", "label": "Core PCE"}],
              "note": "Percent change from 12 months earlier. The Fed’s inflation goal is 2% on this measure."},
    "what": {
        "definition": "The PCE price index measures the prices that people living in the United States, or those "
                      "buying on their behalf, pay for goods and services [[bea-pce]]. <strong>Core PCE</strong> "
                      "excludes food and energy, which makes the underlying inflation trend easier to see "
                      "[[bea-prices]].",
        "formula": "Fisher chain-weighted index using weights from two adjacent periods, with 2017 = 100 "
                   "[[bea-pio-info]]. Inflation rate = (index this month ÷ index 12 months earlier − 1) × 100.",
        "why": "This is the inflation rate the Federal Reserve targets: its goal is 2% a year as measured by the PCE "
               "price index [[fed-faq-2pct]], so it drives decisions about interest rates on car loans, credit cards "
               "and mortgages.",
    },
    "glance": [
        ("Who produces it", "U.S. Bureau of Economic Analysis, a federal statistical agency in the Department of "
         "Commerce [[bea-who]], in the monthly Personal Income and Outlays report [[bea-pce]]"),
        ("Data source", "Mostly BLS consumer and producer price indexes, plus other data [[bea-faq521]] [[bea-ch5]]"),
        ("How often", "Monthly; quarterly and annual figures appear in the GDP release [[bea-pce]]"),
        ("Released", "8:30 a.m. ET; for example, October 2026 data came out November 25, 2026 [[bea-pio-oct26]]"),
    ],
    "measured": [
        ("Who produces it", [
            "The Bureau of Economic Analysis, an agency of the U.S. Department of Commerce [[bea-who]], publishes the "
            "PCE price index each month in the Personal Income and Outlays report; quarterly and annual data are "
            "included in the GDP release [[bea-pce]].",
        ]),
        ("Where the data come from", [
            "There is no separate PCE price survey. “Most PCE price indexes are derived by extrapolating consumer and "
            "producer price indexes from the U.S. Bureau of Labor Statistics” [[bea-faq521]]; for most categories the "
            "closest match is a consumer price index [[bea-ch5]]. Other inputs include Census Bureau surveys (such as "
            "the Monthly Retail Trade Survey and Quarterly Services Survey) and Energy Information Administration data "
            "[[bea-ch5]].",
            "<strong>Scope:</strong> PCE covers purchases by households and by nonprofit institutions serving "
            "households [[bea-ch5]], including spending by third parties on households’ behalf, such as employer-paid "
            "health insurance and medical care paid through government programs [[bea-ch5]]. Some prices are imputed "
            "rather than observed in markets, such as financial services provided without a fee; BEA also publishes a "
            "“market-based” PCE index that leaves those out [[bea-faq83]].",
        ]),
        ("Formula, base year and seasonal adjustment", [
            "BEA uses a Fisher chain-weighted formula with weights from two adjacent periods, expressed as an index "
            "with 2017 = 100 [[bea-pio-info]]; the 2026 annual update kept 2017 as the reference year [[bea-updates]]. "
            "Chain-type indexes avoid the substitution bias of fixed-weight indexes [[bea-ch4]].",
            "Headline figures are seasonally adjusted, using source agencies’ adjusted data where possible and the "
            "Census Bureau’s X-13 ARIMA software otherwise [[bea-ch4]]. Seasonal factors are updated each year for at "
            "least the most recent five years [[bea-ch4]].",
        ]),
        ("Timing and revisions", [
            "Monthly data are released at 8:30 a.m. ET, roughly four weeks after the month ends; for example, October 2026 "
            "data were released November 25, 2026 [[bea-pio-oct26]] [[bea-schedule]].",
            "Each monthly release revises earlier months (the October 2026 release updated April through September) "
            "[[bea-pio-oct26]]. Annual updates reopen about five years of data; the 2026 update covered the first "
            "quarter of 2021 through the first quarter of 2026 [[bea-updates]]. Comprehensive updates bring in "
            "Economic Census benchmarks [[bea-ch4]].",
        ]),
        ("How it differs from the CPI", [
            "BEA breaks the gap into formula, weight, scope and other effects [[bea-faq555]]. <strong>Formula:</strong> "
            "PCE uses a Fisher-Ideal formula; the CPI uses a modified Laspeyres formula [[bea-faq555]]. "
            "<strong>Scope:</strong> PCE includes spending on behalf of households; the CPI covers out-of-pocket "
            "spending [[bea-faq555]]. <strong>Weights:</strong> CPI weights come from a household survey, PCE weights "
            "from business surveys [[bea-recon]]. In BEA’s 2002–2007 comparison, the CPI rose 0.4 percentage point a "
            "year faster, and nearly half of that gap came from the formula [[bea-recon]].",
        ]),
        ("Why the Fed uses it", [
            "The Federal Open Market Committee judges that inflation of 2 percent, “as measured by the annual change in "
            "the price index for personal consumption expenditures,” is most consistent with its mandate over the "
            "longer run [[fed-faq-2pct]]. The Fed uses PCE “largely because it covers a wide range of household "
            "spending,” while also watching the CPI, the PPI and core measures [[fed-faq-pce]].",
        ]),
        ("Known limitations", [
            "The newest months rely partly on other source data or judgmental trends for some services until fuller "
            "data arrive [[bea-ch5]], and imputed prices are not market prices [[bea-faq83]]. Chained-dollar values "
            "are not additive [[bea-pio-info]].",
        ]),
    ],
    "links": [
        ("BEA: PCE price index", "https://www.bea.gov/data/personal-consumption-expenditures-price-index"),
        ("BEA: NIPA Handbook, Chapter 5 (PCE)", "https://www.bea.gov/resources/methodologies/nipa-handbook/pdf/chapter-05.pdf"),
        ("BEA: release schedule", "https://www.bea.gov/news/schedule"),
    ],
    "course": [ox(9, "Inflation", "9.2", "9-2-how-to-measure-changes-in-the-cost-of-living",
                  "How to Measure Changes in the Cost of Living (the textbook covers core inflation and price indexes; "
                  "it does not name the PCE index)")],
}

# ----------------------------------------------------------------------------- Fed funds

DETAILS["fed-funds-rate"] = {
    "fred": ["DFF", "DFEDTARL", "DFEDTARU", "FEDFUNDS"],
    "release_series": "DFF",
    "numbers": [
        {"label": "Effective federal funds rate (daily)", "series": "DFF", "fmt": "pct2", "change": "pp"},
        {"type": "range", "label": "FOMC target range", "lower": "DFEDTARL", "upper": "DFEDTARU"},
    ],
    "chart": {"title": "Effective federal funds rate", "fmt": "pct2", "zero": True,
              "series": [{"id": "FEDFUNDS", "label": "Effective federal funds rate"}],
              "note": "Monthly average of the daily rate."},
    "what": {
        "definition": "The federal funds rate is the interest rate at which depository institutions lend balances at "
                      "the Federal Reserve to other depository institutions overnight [[fed-fomc]]. The Federal Open "
                      "Market Committee (FOMC) sets a target range for it [[nyfed-effr]], and the effective federal "
                      "funds rate (EFFR) measures where trading actually happened [[nyfed-ref]].",
        "formula": "EFFR = the volume-weighted median rate of the previous business day’s overnight federal funds "
                   "trades: the rate at the 50th percentile of transaction volume, rounded to the nearest basis point "
                   "[[nyfed-ref]].",
        "why": "It is the Fed’s main policy lever: when the FOMC raises or lowers it, rates on credit cards, car loans "
               "and savings accounts tend to follow.",
    },
    "glance": [
        ("Who produces it", "The FOMC sets the target range [[nyfed-effr]]; the Federal Reserve Bank of New York "
         "calculates and publishes the EFFR [[nyfed-ref]]. The Fed is the U.S. central bank [[fed-fomc]]"),
        ("Data source", "Administrative transaction reports: every overnight federal funds trade, reported by banks on "
         "the FR 2420 [[nyfed-ref]]"),
        ("How often", "Every business day, about 9:00 a.m. ET, for the prior business day [[nyfed-effr]]"),
        ("Policy decisions", "Eight regularly scheduled FOMC meetings a year [[fed-fomc]]"),
    ],
    "measured": [
        ("Who sets it and who measures it", [
            "The Federal Reserve is the central bank of the United States [[fed-fomc]], a government institution, not "
            "a statistical agency. The <strong>FOMC</strong> establishes the target range for trading in the federal "
            "funds market [[nyfed-effr]]. It has twelve members: the seven members of the Board of Governors, the "
            "president of the Federal Reserve Bank of New York, and four of the remaining eleven Reserve Bank presidents, "
            "who serve one-year rotating terms [[fed-fomc]]. It holds eight regularly scheduled meetings a year "
            "[[fed-fomc]], and minutes come out three weeks after each decision [[fed-cal]].",
            "The <strong>Federal Reserve Bank of New York</strong> calculates the EFFR from daily transaction data "
            "[[nyfed-ref]]. The Board also republishes it in its H.15 Selected Interest Rates release, posted weekdays at "
            "4:15 p.m. [[fed-h15]].",
        ]),
        ("Where the data come from", [
            "Federal funds are domestic unsecured borrowings in U.S. dollars by depository institutions from other "
            "depository institutions and certain other entities, mainly government-sponsored enterprises [[nyfed-effr]].",
            "The EFFR is calculated from overnight federal funds transactions reported by domestic banks and U.S. "
            "branches and agencies of foreign banks on the <strong>FR 2420 Report of Selected Money Market Rates</strong> "
            "[[nyfed-ref]]. This is administrative data—a report of actual trades—not a survey of opinions. Only "
            "overnight trades count: those settled on the trade date and maturing the next business day [[nyfed-ref]].",
            "The New York Fed also publishes the 1st, 25th, 75th and 99th percentiles and total volume [[nyfed-ref]]. "
            "If FR 2420 data are insufficient it may use other data, and it may exclude trades that appear erroneous "
            "[[nyfed-ref]].",
        ]),
        ("How it’s calculated, and a 2016 change", [
            "The EFFR is a volume-weighted median: the rate at the 50th percentile of transaction volume, rounded to the "
            "nearest basis point [[nyfed-ref]]. Before March 1, 2016, it was a volume-weighted mean of rates on brokered "
            "trades [[fed-h15]]; the New York Fed said the median would make the rate more resilient to measurement "
            "issues [[nyfed-2015]].",
        ]),
        ("Timing and revisions", [
            "Published at about 9:00 a.m. ET each business day for the prior business day [[nyfed-effr]], so the lag is "
            "one business day. A rate can be revised only the same day, at about 2:30 p.m. ET, and only if the change "
            "exceeds one basis point; any revision is footnoted [[nyfed-ref]]. Revisions are same-day except in "
            "extraordinary circumstances [[nyfed-ref]].",
        ]),
        ("How the Fed keeps the rate in its target range", [
            "The Fed implements monetary policy by adjusting the interest rate on reserve balances (IORB) [[fed-iorb]]; "
            "changes in the FOMC’s target range come with matching changes in IORB [[fed-iorb]]. The overnight reverse "
            "repurchase agreement (ON RRP) facility is a supplementary tool that helps keep the federal funds rate in "
            "the target range [[fed-onrrp]].",
            "<strong>Latest decision:</strong> on December 9, 2026, the FOMC raised the target range by 1/4 percentage "
            "point to 4 to 4-1/4 percent [[fed-stmt-dec26]], and set IORB at 4.15 percent effective December 10, 2026 "
            "[[fed-impl-dec26]].",
        ]),
        ("Next FOMC meetings", [
            "Scheduled 2027 meetings: January 26–27, March 16–17, April 27–28, June 8–9, July 27–28, September 14–15, "
            "October 26–27 and November 16–17 [[fed-cal]].",
        ]),
    ],
    "links": [
        ("New York Fed: Effective Federal Funds Rate", "https://www.newyorkfed.org/markets/reference-rates/effr"),
        ("New York Fed: reference rate methodology",
         "https://www.newyorkfed.org/markets/reference-rates/additional-information-about-reference-rates"),
        ("Federal Reserve Board: FOMC meeting calendar", "https://www.federalreserve.gov/monetarypolicy/fomccalendars.htm"),
        ("Federal Reserve Board: H.15 Selected Interest Rates", "https://www.federalreserve.gov/releases/h15/"),
    ],
    "course": [
        ox(15, "Monetary Policy and Bank Regulation", "15.3", "15-3-how-a-central-bank-executes-monetary-policy",
           "How a Central Bank Executes Monetary Policy"),
        ox(15, "Monetary Policy and Bank Regulation", "15.4", "15-4-monetary-policy-and-economic-outcomes",
           "Monetary Policy and Economic Outcomes"),
    ],
}


# ----------------------------------------------------------------------------- Government (see details_fiscal.py)
from content.details_fiscal import FISCAL_DETAILS  # noqa: E402

DETAILS.update(FISCAL_DETAILS)

# ----------------------------------------------------------------------------- Phase 2 (see details_p2.py)
from content.details_p2 import _DETAILS as _P2  # noqa: E402

DETAILS.update(_P2)
from content.details_p2b import _DETAILS as _P2B  # noqa: E402

DETAILS.update(_P2B)
