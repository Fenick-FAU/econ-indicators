"""Government section content: federal debt, debt-to-GDP, deficit, revenue, spending, and the budget flow.

Same rules as details.py: every methodology fact carries a [[key]] citation to the producing agency's
own page (Treasury's Bureau of the Fiscal Service, OMB, or FRED's series notes); unconfirmed facts go in
"pending". Numbers come only from data/fiscal.json and data/fred.json.
"""
from content.details import ox

TREAS_LINKS = [
    ("Monthly Treasury Statement (Fiscal Data)", "https://fiscaldata.treasury.gov/datasets/monthly-treasury-statement/"),
    ("Debt to the Penny (Fiscal Data)", "https://fiscaldata.treasury.gov/datasets/debt-to-the-penny/"),
    ("OMB Historical Tables", "https://www.whitehouse.gov/omb/budget/historical-tables/"),
]

COURSE_17 = [
    ox(17, "Government Budgets and Fiscal Policy", "17.3", "17-3-federal-deficits-and-the-national-debt",
       "Federal Deficits and the National Debt"),
    ox(18, "The Impacts of Government Borrowing", "18.1",
       "18-1-how-government-borrowing-affects-investment-and-the-trade-balance",
       "How Government Borrowing Affects Investment and the Trade Balance"),
]

MTS_PRODUCER = ("Who produces it", "The Bureau of the Fiscal Service, part of the U.S. Department of the Treasury, "
                "in the Monthly Treasury Statement (MTS) [[mts-sep25]]. The bureau manages federal payments and "
                "collections and provides government-wide accounting and reporting [[afg-debt]]")
MTS_SOURCE = ("Data source", "Not a survey: accounting reports from federal entities, disbursing officers and "
              "Federal Reserve banks [[mts-sep25]]")
MTS_TIMING = ("How often", "Monthly, normally on the 8th workday of the following month [[mts-sep25]], at 2:00 p.m. "
              "[[mts-nov26]]; long history from OMB’s Historical Tables [[omb-hist]]")
FY_GLANCE = ("Fiscal year", "October 1 to September 30, named for the year it ends: FY 2025 began Oct. 1, 2024 "
             "[[omb-intro]]")

MTS_MEASURED = [
    ("Who produces the numbers", [
        "The Monthly Treasury Statement is prepared by the Bureau of the Fiscal Service, Department of the Treasury, "
        "and released after approval by the Fiscal Assistant Secretary of the Treasury [[mts-sep25]]. Created in 2012, "
        "the bureau manages all federal payments and collections and provides government-wide accounting and "
        "reporting services [[afg-debt]]. It is an accounting office, not a statistical agency: the MTS is “a report "
        "of Government receipts and outlays, based on agency reporting” [[mts-sep25]].",
        "Long-run history on this page comes from the Office of Management and Budget’s Historical Tables "
        "[[omb-hist]]. OMB serves the President in overseeing the implementation of policy across the Executive "
        "Branch [[omb-about]].",
    ]),
    ("Where the data come from", [
        "The MTS is based on data provided by federal entities, disbursing officers, and Federal Reserve banks "
        "[[mts-sep25]]. Figures are on a modified cash basis: receipts are counted when collected, refunds are "
        "subtracted from gross receipts, and interest on the public debt is recognized on an accrual basis "
        "[[mts-sep25]]. Outlays are generally counted when checks are issued, electronic funds are transferred, or "
        "cash payments are made [[mts-nov26]].",
    ]),
    ("Timing", [
        "The MTS is normally released on the 8th workday of the month after the month it covers [[mts-sep25]], at "
        "2:00 p.m.; Treasury publishes the schedule and notes the dates can change, and the September (year-end) "
        "report depends on completing year-end reporting [[mts-nov26]]. The federal fiscal year runs October 1 to "
        "September 30 and is named for the year in which it ends; before fiscal 1977, fiscal years ran July 1 to "
        "June 30, and July–September 1976 was a separate “transition quarter” [[omb-intro]].",
    ]),
    ("Revisions and the official annual figures", [
        "The MTS is not the final word: the official publication of detailed receipts and outlays is the annual "
        "<em>Combined Statement of Receipts, Outlays, and Balances</em> [[mts-sep25]]. The MTS also carries a line "
        "for “Revisions by Federal Agencies to the Prior Budget Results” [[mts-nov26]]. One known estimate: "
        "taxpayers make a single payment for income and Social Security and Medicare taxes, so the MTS estimates the "
        "payroll-tax share, counts individual income taxes as the remainder, and adjusts both once actual amounts are "
        "known [[fd-mts]]. For the same year, OMB’s Historical Tables (used here for history) can differ slightly "
        "from the MTS.",
    ]),
]

GOV_PENDING_INTL = ("How other countries measure government finances (the IMF’s Government Finance Statistics "
                    "standard) — added with country comparisons.")


def mts_row(what, label):
    return {"type": "mts", "what": what, "label": label}


# ----------------------------------------------------------------------------- federal debt

FEDERAL_DEBT = {
    "data_links": [("Debt to the Penny", "https://fiscaldata.treasury.gov/datasets/debt-to-the-penny/"),
                   ("Historical Debt Outstanding", "https://fiscaldata.treasury.gov/datasets/historical-debt-outstanding/")],
    "numbers": [
        {"label": "Total public debt outstanding", "series": "DTP_TOTAL", "fmt": "usd_tril", "change": "pct"},
        {"label": "Debt held by the public", "series": "DTP_PUBLIC", "fmt": "usd_tril", "change": "pct"},
        {"label": "Intragovernmental holdings", "series": "DTP_INTRAGOV", "fmt": "usd_tril", "change": "pct"},
    ],
    "next_text": "Updated every business day with the previous business day’s figures [[fd-dtp]].",
    "chart": {"title": "Federal debt", "fmt": "usd_tril", "zero": True,
              "series": [{"id": "DTP_TOTAL_M", "label": "Total public debt outstanding"},
                         {"id": "DTP_PUBLIC_M", "label": "Held by the public"}],
              "note": "Last Debt to the Penny report of each month. The held-by-the-public line starts in "
                      "September 2001, the first month with monthly figures for it.",
              "source": "U.S. Treasury, Bureau of the Fiscal Service (Debt to the Penny)"},
    "what": {
        "definition": "The national debt is the amount of money the federal government has borrowed to cover the "
                      "outstanding balance of expenses incurred over time [[afg-debt]]. Treasury reports it as "
                      "<strong>total public debt outstanding</strong>, split into debt held by the public and "
                      "intragovernmental holdings [[afg-debt]] [[fd-dtp]].",
        "formula": "Total public debt outstanding = debt held by the public + intragovernmental holdings [[fd-dtp]]",
        "why": "Deficits financed by borrowing add to the debt. Debt held by the public is what the government owes "
               "to holders outside the government, including investors, foreign governments and the Federal Reserve "
               "[[fd-dtp]]; the interest on the debt is one of the largest items in the budget (see the budget flow "
               "diagram).",
    },
    "glance": [
        ("Who produces it", "The Bureau of the Fiscal Service, U.S. Department of the Treasury [[afg-debt]] [[fd-dtp]]"),
        ("What it counts", "Treasury securities outstanding: bills, notes, bonds, TIPS, savings bonds and other "
         "series [[fd-dtp]]"),
        ("How often", "Every business day, for the previous business day [[fd-dtp]]"),
        ("History", "Total debt for each fiscal year back to 1789 [[fd-hdo]]"),
    ],
    "measured": [
        ("Who produces the numbers", [
            "The Bureau of the Fiscal Service, a bureau of the Department of the Treasury created in 2012, manages "
            "federal payments and collections and provides government-wide accounting and reporting [[afg-debt]]. "
            "It publishes the debt every business day in <strong>Debt to the Penny</strong> [[fd-dtp]].",
        ]),
        ("What counts as debt", [
            "<strong>Debt held by the public</strong> is federal debt held by individuals, corporations, state or "
            "local governments, Federal Reserve Banks, foreign governments, and other entities outside the U.S. "
            "government (less Federal Financing Bank securities). It is made up of Treasury bills, notes, bonds, "
            "TIPS, floating rate notes, savings bonds and other series [[fd-dtp]].",
            "<strong>Intragovernmental holdings</strong> are Government Account Series securities held by government "
            "trust funds, revolving funds and special funds, plus Federal Financing Bank securities [[fd-dtp]]. "
            "In other words, money one part of the government owes another; OMB notes that debt held by federal "
            "accounts is mostly held by trust funds [[omb-intro]].",
            "Treasury warns that “total public debt outstanding” is calculated slightly differently in different "
            "datasets, mainly in how Federal Financing Bank debt is treated [[fd-dtp]].",
        ]),
        ("Timing and history", [
            "Debt to the Penny is updated at the end of each business day with data from the previous business day "
            "[[fd-dtp]]. The split between debt held by the public and intragovernmental holdings is available "
            "yearly from 9/30/1997 through 9/30/2001, monthly from 9/30/2001 through 3/31/2005, and daily from "
            "4/4/2005 [[fd-dtp]], so the chart’s held-by-the-public line begins in September 2001.",
            "For the long view, Treasury’s <strong>Historical Debt Outstanding</strong> gives total debt at the end of "
            "each fiscal year from 1789; it has no split between the public and intragovernmental parts [[fd-hdo]].",
        ]),
        ("The debt limit", [
            "The debt ceiling, or debt limit, is a restriction imposed by Congress on the amount of outstanding "
            "national debt. Once it is reached, Treasury can use extraordinary measures authorized by Congress to keep "
            "borrowing for a limited time [[afg-debt]].",
        ]),
    ],
    "pending": [GOV_PENDING_INTL],
    "links": [TREAS_LINKS[1], ("Historical Debt Outstanding", "https://fiscaldata.treasury.gov/datasets/historical-debt-outstanding/"),
              ("America’s Finance Guide: National Debt", "https://fiscaldata.treasury.gov/americas-finance-guide/national-debt/")],
    "course": COURSE_17,
}

# ----------------------------------------------------------------------------- debt to GDP

DEBT_GDP = {
    "fred": ["GFDEGDQ188S"],
    "data_links": [("OMB Historical Tables, Table 7.1", "https://www.whitehouse.gov/omb/budget/historical-tables/")],
    "numbers": [
        {"label": "Total public debt as % of GDP (quarterly)", "series": "GFDEGDQ188S", "fmt": "pct1", "change": "pp"},
        {"label": "Debt held by the public as % of GDP (end of fiscal year)", "series": "OMB_DEBT_PUBLIC_GDP",
         "fmt": "pct1", "change": "pp"},
        {"label": "Gross federal debt as % of GDP (end of fiscal year)", "series": "OMB_DEBT_GROSS_GDP",
         "fmt": "pct1", "change": "pp"},
    ],
    "chart": {"title": "Federal debt as a share of GDP", "fmt": "pct1", "zero": True,
              "series": [{"id": "OMB_DEBT_PUBLIC_GDP", "label": "Held by the public"},
                         {"id": "OMB_DEBT_GROSS_GDP", "label": "Gross federal debt"}],
              "note": "End of each fiscal year, from OMB Historical Tables Table 7.1 (from 1940). Try Max to see "
                      "World War II.",
              "source": "OMB Historical Tables"},
    "what": {
        "definition": "Debt-to-GDP compares what the federal government owes with the size of the economy in a "
                      "year. OMB reports gross federal debt and debt held by the public at the end of each fiscal "
                      "year as percentages of GDP [[omb-hist]]; gross federal debt is debt held by the public plus "
                      "debt held by federal government accounts, mostly trust funds [[omb-intro]].",
        "formula": "Debt-to-GDP = federal debt ÷ GDP × 100. OMB divides by fiscal-year GDP [[omb-intro]]; FRED’s "
                   "quarterly ratio is total public debt ÷ GDP × 100 [[fred-gfdegdq]].",
        "why": "A dollar amount of debt means little without the size of the economy that supports it. The ratio "
               "lets you compare today’s debt with World War II, or with other countries.",
    },
    "glance": [
        ("Who produces it", "OMB, in its Historical Tables (Table 7.1) [[omb-hist]]; FRED computes the quarterly "
         "ratio from Treasury debt and GDP [[fred-gfdegdq]] [[fred-gfdebtn]]"),
        ("How often", "Annual (fiscal years) from OMB [[omb-hist]]; quarterly from FRED [[fred-gfdegdq]]"),
        ("History", "From 1940 in OMB Table 7.1 [[omb-hist]]"),
        ("Revisions", "GDP revisions change the ratio: OMB’s FY2027 tables changed fiscal-year GDP for 2020–2024 "
         "[[omb-intro]]"),
    ],
    "measured": [
        ("Two versions on this page", [
            "<strong>OMB’s fiscal-year ratio</strong> (chart and the two fiscal-year rows): debt at the end of each "
            "fiscal year divided by fiscal-year GDP, from Table 7.1 of the Historical Tables [[omb-hist]] "
            "[[omb-intro]]. Gross federal debt combines debt held by the public and debt held by federal government "
            "accounts, which is mostly held by trust funds [[omb-intro]].",
            "<strong>FRED’s quarterly ratio</strong> (top row): FRED calculates GFDEGDQ188S = ((GFDEBTN/1000)/GDP) × 100, "
            "where GFDEBTN is Treasury’s total public debt at the end of the quarter [[fred-gfdegdq]] "
            "[[fred-gfdebtn]]. It is more current, but it is not the same measure as OMB’s, so the numbers differ.",
        ]),
        ("Why the numbers move", [
            "The ratio rises when debt grows faster than GDP and falls when GDP grows faster than debt. Because the "
            "denominator is GDP, revisions to GDP change past ratios: OMB notes its fiscal-year GDP for 2020 through "
            "2024 differs from the previous year’s edition [[omb-intro]].",
        ]),
    ],
    "pending": ["Debt-to-GDP for other countries uses general government debt (federal + state + local), a "
                "different measure — added with country comparisons."],
    "links": [TREAS_LINKS[2], ("FRED: GFDEGDQ188S", "https://fred.stlouisfed.org/series/GFDEGDQ188S")],
    "course": COURSE_17,
}

# ----------------------------------------------------------------------------- deficit

DEFICIT = {
    "data_links": [TREAS_LINKS[0], ("OMB Historical Tables, Tables 1.1–1.2", "https://www.whitehouse.gov/omb/budget/historical-tables/")],
    "numbers": [
        mts_row("deficit", "Federal deficit (outlays minus receipts)"),
        {"label": "Surplus or deficit (−) as % of GDP", "series": "OMB_SURPLUS_GDP", "fmt": "pct1", "change": "pp"},
    ],
    "chart": {"title": "Federal surplus or deficit (−) as a share of GDP", "fmt": "pct1", "zero": True,
              "series": [{"id": "OMB_SURPLUS_GDP", "label": "Surplus or deficit (−)"}],
              "note": "Fiscal years, from OMB Historical Tables Table 1.2 (from 1930). Below zero = deficit.",
              "source": "OMB Historical Tables"},
    "what": {
        "definition": "A deficit occurs when the federal government’s spending exceeds its revenues; a surplus is the "
                      "opposite [[afg-deficit]]. Treasury measures both with receipts and outlays: a deficit is the "
                      "amount by which outlays exceed receipts [[fd-mts]].",
        "formula": "Deficit = outlays − receipts (for a fiscal year) [[fd-mts]]. OMB and Treasury show it with a "
                   "minus sign as “surplus or deficit (−)” [[omb-hist]].",
        "why": "A deficit has to be financed, for example by borrowing from the public or reducing Treasury’s cash "
               "[[fd-mts]], and borrowing adds to the national debt. Its size relative to the economy is central to "
               "fiscal policy.",
    },
    "glance": [MTS_PRODUCER, MTS_SOURCE, MTS_TIMING, FY_GLANCE],
    "measured": MTS_MEASURED,
    "pending": [GOV_PENDING_INTL],
    "links": TREAS_LINKS + [("America’s Finance Guide: National Deficit",
                             "https://fiscaldata.treasury.gov/americas-finance-guide/national-deficit/")],
    "course": COURSE_17,
}

# ----------------------------------------------------------------------------- revenue

REVENUE = {
    "data_links": DEFICIT["data_links"],
    "numbers": [
        mts_row("receipts", "Federal receipts"),
        {"label": "Receipts as % of GDP", "series": "OMB_RECEIPTS_GDP", "fmt": "pct1", "change": "pp"},
    ],
    "breakdown": "receipts",
    "chart": {"title": "Federal receipts as a share of GDP", "fmt": "pct1", "zero": True,
              "series": [{"id": "OMB_RECEIPTS_GDP", "label": "Receipts"}],
              "note": "Fiscal years, from OMB Historical Tables Table 1.2 (from 1930).",
              "source": "OMB Historical Tables"},
    "what": {
        "definition": "Federal receipts are collections from the public that result from the government’s sovereign "
                      "powers. They consist mainly of taxes, including social insurance taxes, plus items such as "
                      "court fines, certain licenses, and earnings deposited by the Federal Reserve [[mts-nov26]].",
        "formula": "Total receipts = individual income taxes + corporation income taxes + social insurance and "
                   "retirement receipts + excise taxes + estate and gift taxes + customs duties + miscellaneous "
                   "receipts (the Monthly Treasury Statement’s categories). Receipts are counted when collected, net of "
                   "refunds [[mts-sep25]].",
        "why": "Taxes pay for government programs and are a fiscal-policy tool: changing tax rates changes "
               "households’ and businesses’ after-tax income.",
    },
    "glance": [MTS_PRODUCER, MTS_SOURCE, MTS_TIMING, FY_GLANCE],
    "measured": MTS_MEASURED,
    "pending": [GOV_PENDING_INTL],
    "links": TREAS_LINKS,
    "course": [ox(17, "Government Budgets and Fiscal Policy", "17.2", "17-2-taxation", "Taxation")] + COURSE_17[:1],
}

# ----------------------------------------------------------------------------- spending

SPENDING = {
    "data_links": DEFICIT["data_links"],
    "numbers": [
        mts_row("outlays", "Federal outlays"),
        {"label": "Outlays as % of GDP", "series": "OMB_OUTLAYS_GDP", "fmt": "pct1", "change": "pp"},
    ],
    "breakdown": "outlays",
    "chart": {"title": "Federal outlays as a share of GDP", "fmt": "pct1", "zero": True,
              "series": [{"id": "OMB_OUTLAYS_GDP", "label": "Outlays"}],
              "note": "Fiscal years, from OMB Historical Tables Table 1.2 (from 1930).",
              "source": "OMB Historical Tables"},
    "what": {
        "definition": "Treasury measures federal spending as <strong>outlays</strong>: money that has actually been "
                      "paid out, not just promised [[afg-spending]]. Outlays are grouped into budget functions by the "
                      "primary purpose of the activity, such as National Defense or Health [[afg-spending]] "
                      "[[omb-intro]].",
        "formula": "Outlays are stated net of offsetting collections and refunds [[mts-nov26]].",
        "why": "Spending is the other half of fiscal policy, and the budget flow diagram shows where it goes: "
               "Social Security, Medicare, health, interest and defense are the largest functions.",
    },
    "glance": [MTS_PRODUCER, MTS_SOURCE, MTS_TIMING,
               ("Categories", "OMB’s functional structure divides the budget into 18 broad functions, plus "
                "undistributed offsetting receipts and allowances [[omb-intro]]")],
    "measured": MTS_MEASURED + [
        ("Budget functions, and why some lines are negative", [
            "OMB’s functional structure divides the budget into 18 broad areas (functions), each divided into "
            "subfunctions; spending is classified by the primary purpose of the activity [[omb-intro]]. Treasury "
            "describes about 20 categories [[afg-spending]] because two more groupings are needed to cover the whole "
            "budget: allowances and undistributed offsetting receipts [[omb-intro]].",
            "<strong>Undistributed offsetting receipts</strong> are receipts not offset against any specific agency or "
            "function [[omb-intro]]: agencies’ payments as employers into employee retirement funds, interest "
            "received by trust funds, Outer Continental Shelf rents and royalties, and certain other interest "
            "[[mts-nov26]]. They are subtracted, so that line is negative. Because outlays are stated net of offsetting "
            "collections [[mts-nov26]], a function whose collections exceed its payments in a year can also show a "
            "negative amount.",
        ]),
    ],
    "pending": ["How federal outlays differ from government purchases (G) in BEA’s GDP accounts, with BEA’s "
                "definition.", GOV_PENDING_INTL],
    "links": TREAS_LINKS + [("America’s Finance Guide: Federal Spending",
                             "https://fiscaldata.treasury.gov/americas-finance-guide/federal-spending/")],
    "course": [ox(17, "Government Budgets and Fiscal Policy", "17.1", "17-1-government-spending",
                  "Government Spending")] + COURSE_17[:1],
}

# ----------------------------------------------------------------------------- budget flow (Sankey)

BUDGET_FLOW = {
    "sankey": True,
    "data_links": [("Monthly Treasury Statement, Table 9", "https://fiscaldata.treasury.gov/datasets/monthly-treasury-statement/")],
    "numbers": [mts_row("receipts", "Federal receipts"), mts_row("outlays", "Federal outlays"),
                mts_row("deficit", "Federal deficit (outlays minus receipts)")],
    "what": {
        "definition": "This diagram follows one fiscal year of federal money: receipts by source on the left, outlays "
                      "by budget function on the right, and the deficit, the gap between them, which Treasury finances for "
                      "example by borrowing from the public or reducing its cash [[fd-mts]]. It uses Table 9 of the Monthly Treasury Statement, which classifies receipts by "
                      "source and outlays by function [[fd-mts]].",
        "formula": "Receipts + deficit = outlays. The deficit is the amount by which outlays exceed receipts "
                   "[[fd-mts]].",
        "why": "It answers two questions students ask most: where does federal money come from, and where does it go?",
    },
    "glance": [MTS_PRODUCER, MTS_TIMING, FY_GLANCE,
               ("Years available", "Fiscal 2015 to the current year to date, from Treasury’s Fiscal Data API "
                "[[fd-mts]]")],
    "measured": MTS_MEASURED,
    "pending": [],
    "links": TREAS_LINKS[:1] + [("America’s Finance Guide: Federal Spending",
                                 "https://fiscaldata.treasury.gov/americas-finance-guide/federal-spending/")],
    "course": [ox(17, "Government Budgets and Fiscal Policy", "17.1", "17-1-government-spending",
                  "Government Spending"),
               ox(17, "Government Budgets and Fiscal Policy", "17.2", "17-2-taxation", "Taxation")],
}

FISCAL_DETAILS = {
    "federal-debt": FEDERAL_DEBT,
    "debt-to-gdp": DEBT_GDP,
    "federal-deficit": DEFICIT,
    "tax-revenue": REVENUE,
    "government-spending": SPENDING,
    "budget-flow": BUDGET_FLOW,
}
