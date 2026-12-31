"""Phase 2 sections whose producing agency's own pages could not be read from the build environment yet
(the Bureau of Labor Statistics blocks automated requests; CBO's site requires a browser check).

Until those pages are checked, these sections cite only what FRED's series page shows for each series
(official series name, producer, units, frequency, seasonal adjustment). Every methodology fact is listed in
"pending" and shown as not yet confirmed. Numbers and charts are live.
"""
from content.details import ox

BLS_PENDING_COMMON = "BLS survey details: sample size, reference period, release timing and revision schedule."


def fred_src(sid, title, producer):
    return {f"fred-{sid.lower()}": {"title": f"{title} ({sid})",
                                     "publisher": f"FRED, Federal Reserve Bank of St. Louis (data from {producer})",
                                     "url": f"https://fred.stlouisfed.org/series/{sid}", "checked": "2026-12-31"}}


BLS = "U.S. Bureau of Labor Statistics"
SOURCES = {}
for _sid, _title, _prod in [
    ("U6RATE", "Total Unemployed, Plus All Persons Marginally Attached to the Labor Force, Plus Total Employed Part Time "
               "for Economic Reasons, as a Percent of the Civilian Labor Force Plus All Persons Marginally Attached to the "
               "Labor Force (U-6)", BLS),
    ("PAYEMS", "All Employees, Total Nonfarm", BLS),
    ("JTSJOL", "Job Openings: Total Nonfarm (level)", BLS),
    ("JTSJOR", "Job Openings: Total Nonfarm (rate)", BLS),
    ("CES0500000003", "Average Hourly Earnings of All Employees, Total Private", BLS),
    ("LES1252881600Q", "Employed full time: Median usual weekly real earnings: Wage and salary workers: 16 years and over", BLS),
    ("CPILFESL", "Consumer Price Index for All Urban Consumers: All Items Less Food and Energy in U.S. City Average", BLS),
    ("SUUR0000SA0", "Chained Consumer Price Index for All Urban Consumers: All Items in U.S. City Average", BLS),
    ("PPIFIS", "Producer Price Index by Commodity: Final Demand", BLS),
    ("APU0000708111", "Average Price: Eggs, Grade A, Large (Cost per Dozen) in U.S. City Average", BLS),
    ("APU0000709112", "Average Price: Milk, Fresh, Whole, Fortified (Cost per Gallon/3.8 Liters) in U.S. City Average", BLS),
    ("APU0000702111", "Average Price: Bread, White, Pan (Cost per Pound/453.6 Grams) in U.S. City Average", BLS),
    ("APU000074714", "Average Price: Gasoline, Unleaded Regular (Cost per Gallon/3.785 Liters) in U.S. City Average", BLS),
    ("APU000072610", "Average Price: Electricity per Kilowatt-Hour in U.S. City Average", BLS),
    ("CUSR0000SEHA", "Consumer Price Index for All Urban Consumers: Rent of Primary Residence in U.S. City Average", BLS),
    ("OPHNFB", "Nonfarm Business Sector: Labor Productivity (Output per Hour) for All Workers", BLS),
    ("GDPPOT", "Real Potential Gross Domestic Product", "U.S. Congressional Budget Office"),
]:
    SOURCES.update(fred_src(_sid, _title, _prod))


def R(label, series, fmt, change="pct", transform=None):
    r = {"label": label, "series": series, "fmt": fmt, "change": change}
    if transform:
        r["transform"] = transform
    return r


def C(title, fmt, series, zero=False, note="", source="BLS via FRED"):
    return {"title": title, "fmt": fmt, "zero": zero, "note": note, "source": source,
            "series": [dict(id=s[0], label=s[1], **({"transform": s[2]} if len(s) > 2 else {})) for s in series]}


def glance(producer_text, rows):
    return [("Who produces it", producer_text)] + rows


def bls_section(fred, numbers, chart, definition, formula, why, glance_rows, measured, pending, links, course):
    return {"fred": fred, "numbers": numbers, "chart": chart,
            "what": {"definition": definition, "formula": formula, "why": why},
            "glance": glance_rows, "measured": measured,
            "pending": pending + [BLS_PENDING_COMMON], "links": links, "course": course}


NOTE_FRED = ("Until the Bureau of Labor Statistics’ own documentation can be checked for this page, this section states only "
             "what the series’ FRED page shows: its official name, producer, units and seasonal adjustment.")

CPI_LINKS = [("BLS: Consumer Price Index", "https://www.bls.gov/cpi/"),
             ("BLS: CPI Handbook of Methods", "https://www.bls.gov/opub/hom/cpi/")]
CES_LINKS = [("BLS: Current Employment Statistics (payroll survey)", "https://www.bls.gov/ces/"),
             ("BLS: The Employment Situation (latest release)", "https://www.bls.gov/news.release/empsit.toc.htm")]
CPS_LINKS = [("BLS: Labor Force Statistics from the Current Population Survey", "https://www.bls.gov/cps/"),
             ("BLS: The Employment Situation (latest release)", "https://www.bls.gov/news.release/empsit.toc.htm")]

U8 = ox(8, "Unemployment", "8.1", "8-1-how-economists-define-and-compute-unemployment-rate",
        "How Economists Define and Compute Unemployment Rate")
U83 = ox(8, "Unemployment", "8.3", "8-3-what-causes-changes-in-unemployment-over-the-short-run",
         "What Causes Changes in Unemployment over the Short Run")
REAL = ox(6, "The Macroeconomic Perspective", "6.2", "6-2-adjusting-nominal-values-to-real-values",
          "Adjusting Nominal Values to Real Values")
COL = ox(9, "Inflation", "9.2", "9-2-how-to-measure-changes-in-the-cost-of-living",
         "How to Measure Changes in the Cost of Living")
TRACK = ox(9, "Inflation", "9.1", "9-1-tracking-inflation", "Tracking Inflation")

_DETAILS = {}

_DETAILS["u6"] = bls_section(
    ["U6RATE", "UNRATE"],
    [R("U-6 rate", "U6RATE", "pct1", "pp"), R("U-3 unemployment rate (official)", "UNRATE", "pct1", "pp")],
    C("U-6 and U-3 rates", "pct1", [("U6RATE", "U-6"), ("UNRATE", "U-3 (official rate)")], zero=True,
      source="BLS (Current Population Survey) via FRED"),
    "U-6 is the Bureau of Labor Statistics’ broadest published measure of labor underutilization. Its official name spells "
    "out what it counts: “Total Unemployed, Plus All Persons Marginally Attached to the Labor Force, Plus Total Employed "
    "Part Time for Economic Reasons, as a Percent of the Civilian Labor Force Plus All Persons Marginally Attached to the "
    "Labor Force” [[fred-u6rate]].",
    "U-6 = (unemployed + marginally attached + employed part time for economic reasons) ÷ (civilian labor force + "
    "marginally attached) × 100, as its official name describes [[fred-u6rate]].",
    "It adds people the official rate leaves out—those who have given up looking and part-timers who want full-time "
    "work—so it shows slack the headline number can miss.",
    glance("U.S. Bureau of Labor Statistics [[fred-u6rate]]",
           [("Data source", "The Current Population Survey (household survey) [[fred-u6rate]]"),
            ("Units", "Percent, seasonally adjusted, monthly [[fred-u6rate]]")]),
    [("What this page can confirm so far", [NOTE_FRED,
      "The series comes from the Current Population Survey (household survey) [[fred-u6rate]], the same survey behind "
      "the official unemployment rate; see the Unemployment rate section for how that survey works."])],
    ["BLS definitions of “marginally attached” and “part time for economic reasons”.",
     "The full set of alternative measures U-1 through U-6 and how they relate."],
    CPS_LINKS, [U8])

_DETAILS["payroll-jobs"] = bls_section(
    ["PAYEMS"],
    [R("Change in payroll jobs from the prior month", "PAYEMS", "thous", "none", "diff"),
     R("Total nonfarm payroll jobs", "PAYEMS", "thous")],
    C("Monthly change in payroll jobs", "thous", [("PAYEMS", "Change from prior month", "diff")], zero=True,
      note="Computed on this page as the month-to-month change in total nonfarm employment. The spring 2020 swings "
           "dwarf other months; choose a shorter range to see recent months.",
      source="BLS (Current Employment Statistics) via FRED"),
    "Payroll jobs are the Bureau of Labor Statistics’ count of “All Employees, Total Nonfarm” [[fred-payems]], from its "
    "Current Employment Statistics (establishment) survey [[fred-payems]]. The number reported in the news each month is "
    "the change in this count.",
    "Monthly job gain = total nonfarm employment this month − total nonfarm employment last month (calculated on this page).",
    "It is the most closely watched monthly reading of whether employers are hiring or cutting.",
    glance("U.S. Bureau of Labor Statistics [[fred-payems]]",
           [("Data source", "Current Employment Statistics (establishment survey) [[fred-payems]]"),
            ("Units", "Thousands of persons, seasonally adjusted, monthly [[fred-payems]]")]),
    [("What this page can confirm so far", [NOTE_FRED])],
    ["Who is and isn’t counted (e.g., self-employed, farm workers), and why payroll and household survey counts differ.",
     "Size of the establishment survey sample.",
     "Monthly revisions and the annual benchmark revision."],
    CES_LINKS, [U8])

_DETAILS["job-openings"] = bls_section(
    ["JTSJOL", "JTSJOR"],
    [R("Job openings", "JTSJOL", "thous"), R("Job openings rate", "JTSJOR", "pct1", "pp")],
    C("Job openings", "thous", [("JTSJOL", "Job openings")], zero=True, source="BLS (JOLTS) via FRED"),
    "Job openings are the Bureau of Labor Statistics’ series “Job Openings: Total Nonfarm” [[fred-jtsjol]], published as a "
    "level and as a rate [[fred-jtsjor]].",
    "", "Openings show the demand side of the labor market: how many jobs employers are trying to fill.",
    glance("U.S. Bureau of Labor Statistics [[fred-jtsjol]]",
           [("Units", "Level in thousands, seasonally adjusted, monthly [[fred-jtsjol]]")]),
    [("What this page can confirm so far", [NOTE_FRED])],
    ["The JOLTS definition of an opening (what makes a position count as open).",
     "How the job openings rate is calculated.", "JOLTS sample and release lag."],
    [("BLS: Job Openings and Labor Turnover Survey", "https://www.bls.gov/jlt/")], [U83])

_DETAILS["wages"] = bls_section(
    ["CES0500000003"],
    [R("Average hourly earnings, private employees", "CES0500000003", "usd2"),
     R("Growth from a year earlier", "CES0500000003", "pct1", "pp", "yoy")],
    C("Average hourly earnings growth (12-month change)", "pct1", [("CES0500000003", "Average hourly earnings", "yoy")],
      zero=True, source="BLS (Current Employment Statistics) via FRED"),
    "This is the Bureau of Labor Statistics’ “Average Hourly Earnings of All Employees, Total Private” [[fred-ces0500000003]], "
    "from the Current Employment Statistics (establishment) survey [[fred-ces0500000003]].",
    "12-month growth = (this month ÷ same month a year earlier − 1) × 100 (calculated on this page).",
    "Paychecks are how most households share in growth; comparing wage growth with inflation shows whether pay is keeping up.",
    glance("U.S. Bureau of Labor Statistics [[fred-ces0500000003]]",
           [("Units", "Dollars per hour, seasonally adjusted, monthly [[fred-ces0500000003]]")]),
    [("What this page can confirm so far", [NOTE_FRED,
      "Average hourly earnings are not adjusted for inflation; see Real wages for an inflation-adjusted measure."])],
    ["What BLS includes in earnings (overtime, bonuses, benefits).", "Why the average shifts when the mix of jobs changes."],
    CES_LINKS, [REAL])

_DETAILS["real-wages"] = bls_section(
    ["LES1252881600Q"],
    [R("Median usual weekly real earnings, full-time workers (1982–84 dollars)", "LES1252881600Q", "usd0")],
    C("Median usual weekly real earnings", "usd0", [("LES1252881600Q", "Median weekly earnings, 1982–84 dollars")],
      source="BLS (Current Population Survey) via FRED"),
    "Real wages are earnings adjusted for inflation. This page uses the Bureau of Labor Statistics’ “Employed full time: "
    "Median usual weekly real earnings: Wage and salary workers: 16 years and over” [[fred-les1252881600q]], expressed in "
    "1982–84 CPI-adjusted dollars [[fred-les1252881600q]].",
    "Real earnings = nominal earnings ÷ price index × 100 (the general method in the textbook; BLS’s exact deflator is pending).",
    "If prices rise faster than paychecks, workers can buy less even with a raise; real wages capture that.",
    glance("U.S. Bureau of Labor Statistics [[fred-les1252881600q]]",
           [("Data source", "Current Population Survey (household survey) [[fred-les1252881600q]]"),
            ("Units", "1982–84 CPI-adjusted dollars, seasonally adjusted, quarterly [[fred-les1252881600q]]")]),
    [("What this page can confirm so far", [NOTE_FRED])],
    ["Which CPI BLS uses to deflate the earnings.", "Why a median (not an average) is used, and who is included."],
    CPS_LINKS, [REAL])

_DETAILS["core-cpi"] = bls_section(
    ["CPILFESL"],
    [R("Core CPI inflation (12-month change)", "CPILFESL", "pct1", "pp", "yoy"),
     R("Core CPI index (1982–84 = 100)", "CPILFESL", "index1")],
    C("Core CPI inflation (12-month change)", "pct1", [("CPILFESL", "Core CPI", "yoy"), ("CPIAUCNS", "All-items CPI", "yoy")],
      zero=True, note="The all-items line is the headline CPI, for comparison.", source="BLS via FRED"),
    "Core CPI is the Bureau of Labor Statistics’ “Consumer Price Index for All Urban Consumers: All Items Less Food and "
    "Energy in U.S. City Average” [[fred-cpilfesl]]—the CPI with food and energy prices removed.",
    "12-month change = (index this month ÷ index a year earlier − 1) × 100 (calculated on this page).",
    "Food and energy prices swing a lot; leaving them out can show the underlying trend in inflation more clearly.",
    glance("U.S. Bureau of Labor Statistics [[fred-cpilfesl]]",
           [("Units", "Index 1982–1984 = 100, seasonally adjusted, monthly [[fred-cpilfesl]]")]),
    [("What this page can confirm so far", [NOTE_FRED,
      "Core CPI uses the same price survey as the headline CPI; see the CPI section."])],
    ["BLS’s statement on why food and energy are excluded."], CPI_LINKS, [COL])

_DETAILS["chained-cpi"] = bls_section(
    ["SUUR0000SA0"],
    [R("Chained CPI inflation (12-month change)", "SUUR0000SA0", "pct1", "pp", "yoy")],
    C("Chained CPI vs. regular CPI (12-month change)", "pct1",
      [("SUUR0000SA0", "Chained CPI-U", "yoy"), ("CPIAUCNS", "CPI-U", "yoy")], zero=True, source="BLS via FRED"),
    "The chained CPI is the Bureau of Labor Statistics’ “Chained Consumer Price Index for All Urban Consumers: All Items "
    "in U.S. City Average” [[fred-suur0000sa0]].",
    "12-month change = (index this month ÷ index a year earlier − 1) × 100 (calculated on this page).",
    "Comparing it with the regular CPI shows how much the choice of index formula matters for measured inflation.",
    glance("U.S. Bureau of Labor Statistics [[fred-suur0000sa0]]",
           [("Units", "Index December 1999 = 100, not seasonally adjusted, monthly [[fred-suur0000sa0]]")]),
    [("What this page can confirm so far", [NOTE_FRED])],
    ["BLS’s formula for the chained CPI and how it differs from the regular CPI-U.",
     "Why chained CPI figures are preliminary and revised, and when they become final.",
     "Federal uses of the chained CPI (e.g., tax brackets)."], CPI_LINKS, [COL])

_DETAILS["ppi"] = bls_section(
    ["PPIFIS"],
    [R("PPI final demand inflation (12-month change)", "PPIFIS", "pct1", "pp", "yoy"),
     R("PPI final demand index (Nov 2009 = 100)", "PPIFIS", "index1")],
    C("PPI final demand inflation (12-month change)", "pct1", [("PPIFIS", "PPI final demand", "yoy")], zero=True,
      source="BLS via FRED"),
    "The Producer Price Index measures prices from the seller’s side. This page uses the Bureau of Labor Statistics’ "
    "“Producer Price Index by Commodity: Final Demand” [[fred-ppifis]].",
    "12-month change = (index this month ÷ index a year earlier − 1) × 100 (calculated on this page).",
    "Price changes that businesses receive can show up later in consumer prices.",
    glance("U.S. Bureau of Labor Statistics [[fred-ppifis]]",
           [("Units", "Index November 2009 = 100, seasonally adjusted, monthly [[fred-ppifis]]")]),
    [("What this page can confirm so far", [NOTE_FRED])],
    ["What “final demand” covers (goods, services, construction).", "PPI survey design and revision schedule."],
    [("BLS: Producer Price Indexes", "https://www.bls.gov/ppi/")], [COL])

_DETAILS["everyday-prices"] = bls_section(
    ["APU0000708111", "APU0000709112", "APU0000702111", "APU000074714", "APU000072610"],
    [R("Eggs, grade A large, per dozen", "APU0000708111", "usd2"),
     R("Whole milk, per gallon", "APU0000709112", "usd2"),
     R("White bread, per pound", "APU0000702111", "usd2"),
     R("Regular gasoline, per gallon", "APU000074714", "usd2"),
     R("Electricity, per kilowatt-hour", "APU000072610", "usd3")],
    C("Average prices: eggs, milk, bread and gasoline", "usd2",
      [("APU0000708111", "Eggs (dozen)"), ("APU0000709112", "Milk (gallon)"), ("APU0000702111", "Bread (pound)"),
       ("APU000074714", "Gasoline (gallon)")], zero=True,
      note="U.S. city averages, not seasonally adjusted. Electricity, priced per kilowatt-hour, is in the table and in Compare.",
      source="BLS average price data via FRED"),
    "These are the Bureau of Labor Statistics’ average retail prices for specific items in the U.S. city average, such as "
    "“Average Price: Eggs, Grade A, Large (Cost per Dozen)” [[fred-apu0000708111]], whole milk per gallon "
    "[[fred-apu0000709112]], white pan bread per pound [[fred-apu0000702111]], regular unleaded gasoline per gallon "
    "[[fred-apu000074714]] and electricity per kilowatt-hour [[fred-apu000072610]].",
    "", "Prices people see every week make inflation concrete—and show how much single items can swing.",
    glance("U.S. Bureau of Labor Statistics [[fred-apu0000708111]]",
           [("Units", "U.S. dollars, not seasonally adjusted, monthly [[fred-apu0000708111]]")]),
    [("What this page can confirm so far", [NOTE_FRED])],
    ["How BLS collects average prices (which areas, which stores) and how they relate to the CPI.",
     "BLS guidance on using average prices vs. CPI indexes to measure price change."],
    CPI_LINKS + [("BLS: Average price data", "https://www.bls.gov/cpi/factsheets/average-prices.htm")], [TRACK, COL])

_DETAILS["rent"] = bls_section(
    ["CUSR0000SEHA"],
    [R("CPI rent of primary residence (12-month change)", "CUSR0000SEHA", "pct1", "pp", "yoy")],
    C("Rent inflation (12-month change)", "pct1", [("CUSR0000SEHA", "Rent of primary residence", "yoy"),
                                                   ("CPIAUCNS", "All-items CPI", "yoy")], zero=True,
      note="The all-items line is the headline CPI, for comparison.", source="BLS via FRED"),
    "This is the Bureau of Labor Statistics’ “Consumer Price Index for All Urban Consumers: Rent of Primary Residence in "
    "U.S. City Average” [[fred-cusr0000seha]].",
    "12-month change = (index this month ÷ index a year earlier − 1) × 100 (calculated on this page).",
    "Housing is the biggest monthly bill for many renters, and rent is a large part of the CPI.",
    glance("U.S. Bureau of Labor Statistics [[fred-cusr0000seha]]",
           [("Units", "Index 1982–1984 = 100, seasonally adjusted, monthly [[fred-cusr0000seha]]")]),
    [("What this page can confirm so far", [NOTE_FRED])],
    ["How the CPI housing survey samples rents, and why CPI rent moves slowly compared with new-lease rent measures.",
     "Rent’s weight in the CPI and owners’ equivalent rent."], CPI_LINKS, [COL])

_DETAILS["productivity"] = bls_section(
    ["OPHNFB"],
    [R("Labor productivity growth (from 4 quarters earlier)", "OPHNFB", "pct1", "pp", "yoy"),
     R("Output per hour index (2017 = 100)", "OPHNFB", "index1")],
    C("Labor productivity growth (4-quarter change)", "pct1", [("OPHNFB", "Output per hour, nonfarm business", "yoy")],
      zero=True, source="BLS via FRED"),
    "Labor productivity is output per hour worked. This page uses the Bureau of Labor Statistics’ “Nonfarm Business "
    "Sector: Labor Productivity (Output per Hour) for All Workers” [[fred-ophnfb]].",
    "Labor productivity = output ÷ hours worked; growth here = change from four quarters earlier (calculated on this page).",
    "Over the long run, rising output per hour is what lets wages and living standards rise.",
    glance("U.S. Bureau of Labor Statistics [[fred-ophnfb]]",
           [("Units", "Index 2017 = 100, seasonally adjusted, quarterly [[fred-ophnfb]]")]),
    [("What this page can confirm so far", [NOTE_FRED])],
    ["How BLS measures output and hours for the nonfarm business sector.",
     "Preliminary vs. revised productivity releases."],
    [("BLS: Productivity", "https://www.bls.gov/productivity/")],
    [ox(7, "Economic Growth", "7.2", "7-2-labor-productivity-and-economic-growth", "Labor Productivity and Economic Growth")])

_DETAILS["potential-gdp"] = bls_section(
    ["GDPPOT", "GDPC1"],
    [R("Output gap: real GDP vs. potential (percent)", "OUTPUT_GAP", "pct1", "pp"),
     R("Real potential GDP (CBO estimate)", "GDPPOT", "usd_tril")],
    C("Output gap: real GDP compared with CBO potential", "pct1", [("OUTPUT_GAP", "Output gap")], zero=True,
      note="Computed on this page as (real GDP ÷ CBO potential GDP − 1) × 100. Above zero: output above potential.",
      source="BEA and CBO via FRED"),
    "Potential GDP is an estimate, not a measurement. This page uses the Congressional Budget Office’s “Real Potential "
    "Gross Domestic Product” [[fred-gdppot]].",
    "Output gap = (real GDP ÷ real potential GDP − 1) × 100 (calculated on this page).",
    "Comparing actual output with potential shows whether the economy is running hot or has slack—key for the AD–AS model.",
    glance("U.S. Congressional Budget Office (CBO) [[fred-gdppot]]",
           [("Units", "Billions of chained 2017 dollars, quarterly [[fred-gdppot]]"),
            ("Projections", "CBO’s series runs years into the future; this page drops future quarters and shows estimates "
                            "of past potential only [[fred-gdppot]]")]),
    [("What this page can confirm so far",
      ["Until the Congressional Budget Office’s own documentation can be checked for this page, this section states only "
       "what the series’ FRED page shows: its official name, producer and units.",
       "FRED’s copy of the series extends into future quarters [[fred-gdppot]]; those are CBO projections, so this page "
       "leaves them out of the numbers and chart."])],
    ["CBO’s definition of potential output and how it is estimated.",
     "How often CBO revises potential GDP, and the date of the current vintage."],
    [("CBO: Budget and Economic Data", "https://www.cbo.gov/data/budget-economic-data")],
    [ox(11, "The Aggregate Demand/Aggregate Supply Model", "11.2",
        "11-2-building-a-model-of-aggregate-demand-and-aggregate-supply",
        "Building a Model of Aggregate Demand and Aggregate Supply (potential GDP)")])

_DETAILS["potential-gdp"]["pending"].remove(BLS_PENDING_COMMON)
