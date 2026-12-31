"""Phase 2 U.S. indicators researched from BEA, Federal Reserve, Census Bureau, Labor Department, University of Michigan, Freddie Mac, FHFA and Treasury documentation.

Generated from research drafts whose every [[key]] citation was checked word for word against saved copies of the
agency pages (see sources). Same rules as details.py: unconfirmed facts stay in "pending".
"""
from content.details import ox, oxm

_DETAILS = {'gdp-per-capita': {'fred': ['A939RX0Q048SBEA'],
                    'numbers': [{'label': 'Real GDP per person (chained 2017 dollars, annual rate)',
                                 'series': 'A939RX0Q048SBEA',
                                 'fmt': 'usd0',
                                 'change': 'pct'}],
                    'chart': {'title': 'Real GDP per capita',
                              'fmt': 'usd0',
                              'zero': False,
                              'note': '',
                              'source': 'BEA via FRED',
                              'series': [{'id': 'A939RX0Q048SBEA', 'label': 'Real GDP per capita'}]},
                    'what': {'definition': 'Real GDP per capita is the economy’s inflation-adjusted output per '
                                           'person. BEA publishes it in NIPA Table 7.1, “Selected Per Capita '
                                           'Product and Income Series in Current and Chained Dollars” '
                                           '[[bea-nipa-tables]]. Real GDP is GDP adjusted to remove the effects of '
                                           'inflation [[bea-learn-gdp]], expressed in chained (2017) dollars '
                                           '[[bea-ch4]].',
                             'formula': 'Real GDP per capita = real GDP ÷ population. BEA lists its per capita GDP '
                                        'series as a “Ratio” and publishes the “Population (midperiod, thousands)” '
                                        'in the same table [[bea-nipa-series]].',
                             'why': 'Dividing by population lets you see whether output is growing faster than the '
                                    'number of people sharing it—a rough gauge of average living standards over '
                                    'time.'},
                    'glance': [('Who produces it',
                                'U.S. Bureau of Economic Analysis (BEA), in the National Income and Product '
                                'Accounts (NIPAs), Table 7.1 [[bea-nipa-tables]]'),
                               ('Data source',
                                'GDP is compiled from many federal and private sources, not one survey '
                                '[[bea-ch3]]; the population figure is a midperiod count published in the same '
                                'table [[bea-nipa-series]]'),
                               ('How often', 'Quarterly and annual, following GDP [[bea-learn-gdp]]'),
                               ('Units', 'Chained (2017) dollars per person [[bea-nipa-tables]] [[bea-ch4]]')],
                    'measured': [('Where the numbers come from',
                                  ['The numerator is real GDP, which BEA builds from federal agency data that '
                                   '“provide the backbone of the estimates” [[bea-ch3]] and revises on the same '
                                   'cycle as GDP: advance, second and third quarterly estimates, then annual '
                                   'updates each September [[bea-ch1]].',
                                   'The denominator is the U.S. population; BEA’s per capita table carries a line '
                                   'for “Population (midperiod, thousands)” [[bea-nipa-series]].']),
                                 ('Why GDP (and not GNP) is divided by population',
                                  ['GDP covers production within U.S. borders. BEA notes that this treatment '
                                   '“aligns gross domestic product (GDP), the principal measure of U.S. '
                                   'production, with other U.S. statistics, such as population and employment” '
                                   '[[bea-ch2]].']),
                                 ('Known limitations',
                                  ['Per capita GDP is an average: it says nothing about how output or income is '
                                   'shared. BEA also stresses that GDP “is not a measure of well-being” '
                                   '[[bea-primer]]. Like GDP, the series is revised as more complete source data '
                                   'arrive [[bea-ch1]].'])],
                    'pending': ['Which Census Bureau population estimates BEA uses for the national (NIPA Table '
                                '7.1) population line, and how monthly/quarterly midperiod values are derived (BEA '
                                'FAQ 1462 covers only state and county per capita income).',
                                'Confirmation that Table 7.1 is updated with every quarterly GDP release (advance, '
                                'second, third).',
                                'BEA’s own statement of the per capita formula (the register shows the series as a '
                                'ratio but does not spell out the division).'],
                    'links': [('BEA: Gross Domestic Product (latest release)',
                               'https://www.bea.gov/data/gdp/gross-domestic-product'),
                              ('BEA: NIPA Handbook (methodology)',
                               'https://www.bea.gov/resources/methodologies/nipa-handbook'),
                              ('BEA: release schedule', 'https://www.bea.gov/news/schedule')],
                    'course': [('macro',
                                6,
                                'The Macroeconomic Perspective',
                                '6.4',
                                '6-4-comparing-gdp-among-countries',
                                'Comparing GDP among Countries'),
                               ('macro',
                                7,
                                'Economic Growth',
                                '7.1',
                                '7-1-the-relatively-recent-arrival-of-economic-growth',
                                'The Relatively Recent Arrival of Economic Growth')]},
 'gdp-deflator': {'fred': ['GDPDEF'],
                  'numbers': [{'label': 'GDP deflator inflation (from 4 quarters earlier)',
                               'series': 'GDPDEF',
                               'fmt': 'pct1',
                               'change': 'pp',
                               'transform': 'yoy'},
                              {'label': 'GDP price deflator (2017 = 100)',
                               'series': 'GDPDEF',
                               'fmt': 'index1',
                               'change': 'pct'}],
                  'chart': {'title': 'GDP deflator inflation (4-quarter change)',
                            'fmt': 'pct1',
                            'zero': True,
                            'note': '',
                            'source': 'BEA via FRED',
                            'series': [{'id': 'GDPDEF', 'label': 'GDP deflator inflation', 'transform': 'yoy'}]},
                  'what': {'definition': 'The GDP implicit price deflator is “the ratio of the current-dollar '
                                         'value of a series, such as gross domestic product (GDP), to its '
                                         'corresponding chained-dollar value, multiplied by 100” [[bea-faq513]]. '
                                         'Its value is very close to the chain-type GDP price index [[bea-ch4]], '
                                         'which covers goods and services produced in the United States, including '
                                         'exports; “Prices of imports are excluded” [[bea-gdp-price]].',
                           'formula': 'GDP deflator = (nominal GDP ÷ real GDP in chained 2017 dollars) × 100 '
                                      '[[bea-faq513]] [[bea-ch4]]',
                           'why': 'The deflator is the broadest price measure for the whole economy: it shows how '
                                  'much of the rise in nominal GDP is higher prices rather than more output.'},
                  'glance': [('Who produces it',
                              'U.S. Bureau of Economic Analysis, published in NIPA Table 1.1.9 [[bea-faq513]] '
                              '[[bea-nipa-tables]]'),
                             ('Data source',
                              'Derived from BEA’s own current-dollar and chained-dollar GDP estimates [[bea-ch4]]'),
                             ('How often', 'Quarterly and annual, with GDP [[bea-learn-gdp]]'),
                             ('Released',
                              'With the GDP estimates; BEA’s GDP price index page lists the next release as '
                              'December 23, 2026 [[bea-gdp-price]], the date of the third estimate of '
                              'third-quarter GDP [[bea-schedule]]')],
                  'measured': [('How it is calculated',
                                ['BEA computes real GDP with chain-type indexes “calculated using a Fisher '
                                 'formula” [[bea-ch2]]. The chained-dollar estimates “are used in the calculation '
                                 'of another price index, the implicit price deflator (IPD)” [[bea-ch4]], by '
                                 'dividing current-dollar GDP by chained-dollar GDP and multiplying by 100 '
                                 '[[bea-faq513]].',
                                 'For all aggregates and periods, “the value of the IPD is very close to the value '
                                 'of the corresponding chain-type price index” [[bea-ch4]]. Before chain-type '
                                 'measures were introduced in 1996, the IPD was defined using constant-dollar '
                                 'values instead [[bea-ch4]].']),
                               ('What it covers (and how it differs from other price measures)',
                                ['The GDP price measures cover “the prices of goods and services produced in the '
                                 'United States” [[bea-ch2]], including those exported, while “Prices of imports '
                                 'are excluded” [[bea-gdp-price]]. BEA’s example: an increase in the import price '
                                 'of a foreign-built car would not directly affect the GDP price index, because '
                                 'imports are not included in GDP [[bea-ch2]].',
                                 'By contrast, the PCE price index “measures the prices paid for the goods and '
                                 'services purchased by ‘persons’” [[bea-ch2]]. BEA also uses the GDP deflator to '
                                 'compute real gross domestic income: “Real GDI is calculated as current-dollar '
                                 'GDI deflated by the implicit price deflator (IPD) for GDP” [[bea-ch2]].']),
                               ('Timing and revisions',
                                ['Because it is built from GDP, the deflator follows GDP’s release cycle: advance, '
                                 'second and third estimates near the end of the first, second and third months '
                                 'after the quarter [[bea-ch1]], annual updates each September [[bea-ch1]], and '
                                 'comprehensive updates about every 5 years [[bea-ch1]].'])],
                  'pending': ['Whether BEA features the chain-type GDP price index or the implicit price deflator '
                              'as its headline GDP inflation measure in the news release (both are published).'],
                  'links': [('BEA: GDP Price Index', 'https://www.bea.gov/data/prices-inflation/gdp-price-index'),
                            ('BEA FAQ: What is an implicit price deflator?', 'https://www.bea.gov/help/faq/513'),
                            ('BEA: NIPA Handbook, Chapter 4 (Estimating Methods)',
                             'https://www.bea.gov/resources/methodologies/nipa-handbook/pdf/chapter-04.pdf')],
                  'course': [('macro',
                              6,
                              'The Macroeconomic Perspective',
                              '6.2',
                              '6-2-adjusting-nominal-values-to-real-values',
                              'Adjusting Nominal Values to Real Values'),
                             ('macro',
                              9,
                              'Inflation',
                              '9.2',
                              '9-2-how-to-measure-changes-in-the-cost-of-living',
                              'How to Measure Changes in the Cost of Living')]},
 'gdp-components': {'fred': ['PCEC', 'GPDI', 'GCE', 'NETEXP', 'GDP'],
                    'numbers': [{'label': 'Consumption (C), share of GDP',
                                 'series': 'SHARE_PCEC',
                                 'fmt': 'pct1',
                                 'change': 'pp'},
                                {'label': 'Investment (I), share of GDP',
                                 'series': 'SHARE_GPDI',
                                 'fmt': 'pct1',
                                 'change': 'pp'},
                                {'label': 'Government (G), share of GDP',
                                 'series': 'SHARE_GCE',
                                 'fmt': 'pct1',
                                 'change': 'pp'},
                                {'label': 'Net exports (NX), share of GDP',
                                 'series': 'SHARE_NETEXP',
                                 'fmt': 'pct1',
                                 'change': 'pp'}],
                    'chart': {'title': 'GDP components as a share of GDP',
                              'fmt': 'pct1',
                              'zero': True,
                              'note': 'Shares computed on this page from nominal BEA series (PCEC, GPDI, GCE, '
                                      'NETEXP divided by GDP).',
                              'source': 'BEA via FRED',
                              'series': [{'id': 'SHARE_PCEC', 'label': 'Consumption (C)'},
                                         {'id': 'SHARE_GPDI', 'label': 'Investment (I)'},
                                         {'id': 'SHARE_GCE', 'label': 'Government (G)'},
                                         {'id': 'SHARE_NETEXP', 'label': 'Net exports (NX)'}]},
                    'what': {'definition': 'The expenditures approach measures GDP as “the sum of goods and '
                                           'services sold to final users” [[bea-ch2]]: personal consumption '
                                           'expenditures (C), gross private domestic investment (I), government '
                                           'consumption expenditures and gross investment (G), and net exports of '
                                           'goods and services (X − M) [[bea-ch2]]. BEA publishes each component’s '
                                           'share of current-dollar GDP [[bea-ch2]] in NIPA Table 1.1.10 '
                                           '[[bea-nipa-tables]].',
                             'formula': 'GDP = C + I + G + (X − M) [[bea-ch2]]; share of a component = component ÷ '
                                        'GDP × 100, using current dollars [[bea-ch4]]',
                             'why': 'The shares show who is buying what the economy produces—households, '
                                    'businesses, government, or the rest of the world—and which part of spending '
                                    'is driving a change in GDP.'},
                    'glance': [('C: consumption',
                                'Goods and services purchased by households and nonprofit institutions serving '
                                'households (NPISHs) resident in the United States [[bea-ch5]]'),
                               ('I: investment',
                                'Private fixed investment in structures, equipment and intellectual property '
                                'products, plus the change in private inventories [[bea-ch6]] [[bea-ch2]]'),
                               ('G: government',
                                'Federal, state and local spending to provide services to the public, plus '
                                'government investment in fixed assets; transfer payments are excluded '
                                '[[bea-ch9]]'),
                               ('NX: net exports', 'Exports minus imports of goods and services [[bea-ch8]]')],
                    'measured': [('Consumption (C)',
                                  ['PCE “measures the goods and services purchased by ‘persons’—that is, by '
                                   'households and by nonprofit institutions serving households (NPISHs)—who are '
                                   'resident in the United States” [[bea-ch5]]. It includes imputed purchases, '
                                   'such as the rental value of owner-occupied housing, so that PCE does not '
                                   'change with whether housing is rented or owned [[bea-ch5]]. BEA describes it '
                                   'as accounting for “about two-thirds of domestic final spending” [[bea-ch5]].']),
                                 ('Investment (I)',
                                  ['Private fixed investment “measures spending by private businesses, nonprofit '
                                   'institutions, and households on fixed assets in the U.S. economy” '
                                   '[[bea-ch6]]—structures, equipment and intellectual property products '
                                   '[[bea-ch6]]. Residential investment—primarily new construction of '
                                   'single-family and multifamily units—is included here [[bea-ch2]].',
                                   'The change in private inventories is also part of gross private domestic '
                                   'investment [[bea-ch2]]. BEA calls inventory investment “one of the most '
                                   'volatile components of gross domestic product” [[bea-ch7]].']),
                                 ('Government (G)',
                                  ['Government consumption expenditures and gross investment covers spending “to '
                                   'produce and provide services to the public, such as national defense and '
                                   'public school education,” plus spending on fixed assets such as highway '
                                   'construction [[bea-ch9]]. Transfer payments such as Social Security are not '
                                   'purchases of output: they “are not counted as production and are therefore '
                                   'excluded” [[bea-ch9]].']),
                                 ('Net exports (X − M)',
                                  ['Exports are the part of U.S. production provided to the rest of the world; '
                                   'imports are the part of U.S. spending accounted for by goods and services from '
                                   'the rest of the world [[bea-ch8]]. Imports are subtracted because their value '
                                   'is already included in C, I and G [[bea-primer]]. Net exports is the NIPA '
                                   'counterpart of the “balance on goods and services” in BEA’s international '
                                   'accounts [[bea-ch8]].']),
                                 ('Why shares use current dollars',
                                  ['Chained-dollar components “are not additive and thus do not yield accurate '
                                   'measures of shares” [[bea-ch4]]. BEA therefore provides “percentage shares '
                                   'that are based on current-dollar values” and says these should be used to '
                                   'indicate the relative importance of components [[bea-ch4]].']),
                                 ('Timing',
                                  ['All four components are published with each GDP estimate: advance, second and '
                                   'third estimates each quarter [[bea-ch1]]. PCE is also available monthly; for '
                                   'example, January PCE is released at the end of February [[bea-ch5]].'])],
                    'pending': [],
                    'links': [('BEA: Gross Domestic Product (latest release)',
                               'https://www.bea.gov/data/gdp/gross-domestic-product'),
                              ('BEA: NIPA Handbook chapters 5–9 (C, I, NX, G)',
                               'https://www.bea.gov/resources/methodologies/nipa-handbook')],
                    'course': [('macro',
                                6,
                                'The Macroeconomic Perspective',
                                '6.1',
                                '6-1-measuring-the-size-of-the-economy-gross-domestic-product',
                                'Measuring the Size of the Economy: Gross Domestic Product')]},
 'personal-saving-rate': {'fred': ['PSAVERT'],
                          'numbers': [{'label': 'Personal saving rate',
                                       'series': 'PSAVERT',
                                       'fmt': 'pct1',
                                       'change': 'pp'}],
                          'chart': {'title': 'Personal saving rate',
                                    'fmt': 'pct1',
                                    'zero': True,
                                    'note': '',
                                    'source': 'BEA via FRED',
                                    'series': [{'id': 'PSAVERT', 'label': 'Personal saving rate'}]},
                          'what': {'definition': 'The personal saving rate is “personal saving as a percentage of '
                                                 'disposable personal income” [[bea-pio-info]]. Personal saving is '
                                                 'personal income less personal outlays and personal current '
                                                 'taxes; disposable personal income is personal income less '
                                                 'personal current taxes [[bea-pio-info]].',
                                   'formula': 'Saving rate = (disposable personal income − personal outlays) ÷ '
                                              'disposable personal income × 100, where personal outlays = PCE + '
                                              'personal interest payments + personal current transfer payments '
                                              '[[bea-pio-info]] [[bea-faq512]]',
                                   'why': 'It shows how much of their after-tax income households are setting '
                                          'aside rather than spending.'},
                          'glance': [('Who produces it',
                                      'U.S. Bureau of Economic Analysis, in the monthly Personal Income and '
                                      'Outlays estimates [[bea-ch1]] [[bea-pio-oct26]]'),
                                     ('Data source',
                                      'Built from BEA’s income and spending estimates; wages, the largest part of '
                                      'income, start from the BLS payroll survey [[bea-faq514]]'),
                                     ('How often',
                                      'Monthly (NIPA Table 2.6) [[bea-psr]], with quarterly estimates published '
                                      'alongside GDP [[bea-faq512]]'),
                                     ('Released',
                                      '8:30 a.m.; October 2026 figures came out November 25, 2026 '
                                      '[[bea-pio-oct26]], and November’s are scheduled for December 23, 2026 '
                                      '[[bea-schedule]]')],
                          'measured': [('Who produces it',
                                        ['BEA’s monthly estimates of personal income and outlays “provide current '
                                         'information on consumer income, spending, and saving” [[bea-ch1]]. '
                                         'Personal income and outlays is one of BEA’s designated “principal '
                                         'economic indicators” [[bea-ch1]].']),
                                       ('What counts as income, spending and saving',
                                        ['Personal income is income received by persons from all sources; it “does '
                                         'not include realized or unrealized capital gains or losses” '
                                         '[[bea-pio-info]]. Personal outlays is “the sum of PCE, personal interest '
                                         'payments, and personal current transfer payments” [[bea-pio-info]].',
                                         'BEA explains that capital gains are left out partly because “to spend a '
                                         'capital gain, the asset that has appreciated must first be sold” '
                                         '[[bea-faq67]], and because the NIPA measure of saving is the one for '
                                         '“measuring funds made available to finance new investment” '
                                         '[[bea-faq67]].',
                                         'Saving can be negative: if spending, interest and net transfers exceed '
                                         'disposable income, “personal saving will be negative” [[bea-faq65]], for '
                                         'example when households draw down savings, sell assets or borrow '
                                         '[[bea-faq65]].']),
                                       ('Where the data come from',
                                        ['BEA estimates wages and salaries—the largest component of personal '
                                         'income—from the latest month’s BLS payroll survey, later revised with '
                                         'administrative wage data received “4½ months after the end of the '
                                         'reference quarter” [[bea-faq514]].']),
                                       ('Timing and revisions',
                                        ['Levels are expressed at seasonally adjusted annual rates '
                                         '[[bea-pio-info]]. Saving is estimated as disposable income minus '
                                         'outlays, so revisions to either one change the saving rate '
                                         '[[bea-faq512]].',
                                         'With the “second” quarterly GDP release, BEA updates the previous '
                                         'quarter’s personal income, disposable income, saving and saving rate '
                                         'using preliminary tabulations from the BLS quarterly census of '
                                         'employment and wages [[bea-faq512]]. Annual updates of the NIPAs are now '
                                         'released each September (they were typically released in July before '
                                         '2022) [[bea-ch1]], and comprehensive updates come about every 5 years '
                                         '[[bea-ch1]].',
                                         'Over the decades, successive comprehensive revisions “have generally '
                                         'resulted in upward revisions to the level of the personal saving rate” '
                                         '[[bea-faq512]].'])],
                          'pending': ['NIPA Handbook source-data summary for the other personal income components '
                                      '(BEA has not yet posted handbook chapters for transfer receipts and '
                                      'personal current taxes; Chapter 10 covers compensation only).',
                                      'Why “Personal Income and Outlays” is released about four weeks after the '
                                      'month ends, stated as a rule in BEA documentation (only individual release '
                                      'dates were confirmed).'],
                          'links': [('BEA: Personal Saving Rate',
                                     'https://www.bea.gov/data/income-saving/personal-saving-rate'),
                                    ('BEA: Personal Income and Outlays—additional information',
                                     'https://www.bea.gov/news/pio-release-additional-information'),
                                    ('BEA FAQ: How has BEA revised the personal saving rate over time?',
                                     'https://www.bea.gov/help/faq/512')],
                          'course': [('macro',
                                      10,
                                      'The International Trade and Capital Flows',
                                      '10.4',
                                      '10-4-the-national-saving-and-investment-identity',
                                      'The National Saving and Investment Identity'),
                                     ('macro',
                                      12,
                                      'The Keynesian Perspective',
                                      '12.2',
                                      '12-2-the-building-blocks-of-keynesian-analysis',
                                      'The Building Blocks of Keynesian Analysis (consumption and saving)')]},
 'trade-balance': {'fred': ['BOPGSTB'],
                   'numbers': [{'label': 'Trade balance, goods and services (monthly, seasonally adjusted; '
                                         'negative = deficit)',
                                'series': 'BOPGSTB',
                                'fmt': 'usd_mil',
                                'change': 'abs'}],
                   'chart': {'title': 'U.S. trade balance in goods and services',
                             'fmt': 'usd_mil',
                             'zero': True,
                             'note': 'Monthly, not at an annual rate. Below zero means a deficit.',
                             'source': 'BEA and Census via FRED',
                             'series': [{'id': 'BOPGSTB', 'label': 'Trade balance'}]},
                   'what': {'definition': 'The trade balance is the difference between U.S. exports and imports of '
                                          'goods and services [[bea-tgs]]. BEA and the Census Bureau release it '
                                          'monthly; the monthly balance on goods and services (“also known as the '
                                          '‘trade balance’”) is a Principal Federal Economic Indicator '
                                          '[[bea-iea-cm]].',
                            'formula': 'Trade balance = exports of goods and services − imports of goods and '
                                       'services [[bea-tgs]]; a negative value is a deficit (imports exceed '
                                       'exports) [[bea-ch8]]',
                            'why': 'It tracks, month by month, whether the United States is selling more to the '
                                   'rest of the world than it buys from it.'},
                   'glance': [('Who produces it', 'BEA jointly with the U.S. Census Bureau [[bea-iea-cm]]'),
                              ('Data source',
                               'Goods: Customs and Border Protection documents compiled by the Census Bureau '
                               '[[bea-trade-oct26-pdf]]; services: BEA surveys and other reports [[bea-iea-cm]]'),
                              ('How often', 'Monthly, about 35 days after the end of the month [[bea-iea-cm]]'),
                              ('Released',
                               '8:30 a.m. Eastern [[census-trade-sched]]; October 2026 data came out December 8, '
                               '2026, and November data are scheduled for January 7, 2027 [[census-trade-sched]]')],
                   'measured': [('Who produces it',
                                 ['The monthly statistics “are released by the U.S. Bureau of Economic Analysis '
                                  'jointly with the U.S. Census Bureau” in a joint news release [[bea-iea-cm]]. '
                                  'The Census Bureau’s legal authority comes from Title 13, which “directs the '
                                  'Secretary of Commerce to collect, compile, and publish foreign trade statistics '
                                  'on a monthly and cumulative basis” [[census-trade-guide]].']),
                                ('Goods: where the data come from',
                                 ['Goods data are not from a sample survey. They “are compiled from the documents '
                                  'collected by U.S. Customs and Border Protection (CBP)” [[bea-trade-oct26-pdf]]. '
                                  'Exporters file Electronic Export Information through the Automated Export '
                                  'System, and “Filing the EEI is mandatory” [[census-trade-guide]]. For exports '
                                  'to Canada, the United States substitutes Canadian import statistics under a '
                                  '1987 agreement [[census-trade-guide]].',
                                  'Exports are valued “at the f.a.s. (free alongside ship) value” at the U.S. port '
                                  'of export; imports at the CBP-appraised value, excluding import duties, freight '
                                  'and insurance [[bea-trade-oct26-pdf]].',
                                  'Goods are shown on two bases: the <strong>Census basis</strong> (the customs '
                                  'records) and the <strong>balance of payments (BOP) basis</strong>, which '
                                  'adjusts the Census data to the concepts of BEA’s accounts [[bea-iea-cm]]. The '
                                  'headline balance is on a BOP basis unless otherwise specified '
                                  '[[bea-trade-oct26]].']),
                                ('Services: where the data come from',
                                 ['Monthly services figures are based on quarterly, annual and benchmark surveys '
                                  'and on government and private reports; where monthly data are not available, '
                                  'BEA interpolates from quarterly statistics using “the modified Denton '
                                  'proportional first difference method” [[bea-iea-cm]]. Monthly services are '
                                  'published seasonally adjusted only [[bea-iea-cm]].']),
                                ('Seasonal adjustment',
                                 ['Census-basis goods are seasonally adjusted with the X-11 ARIMA functionality of '
                                  'the Census Bureau’s X-13ARIMA-SEATS software, at the level of end-use '
                                  'commodities [[bea-iea-cm]].']),
                                ('Timing and revisions',
                                 ['Preliminary statistics come out “about 35 days after the end of the reference '
                                  'month” and are revised the following month [[bea-iea-cm]]. The March, June, '
                                  'September and December releases revise the previous six months, and each June '
                                  'brings an annual update [[bea-trade-oct26-pdf]] [[bea-iea-cm]].',
                                  'Monthly trade feeds GDP: for the advance GDP estimate, the third month’s full '
                                  'trade data are not yet available, so BEA uses the Census Bureau’s Advance '
                                  'Report with adjustments [[bea-trade-oct26-pdf]].']),
                                ('How it relates to net exports in GDP',
                                 ['NIPA net exports corresponds to the international accounts’ “balance on goods '
                                  'and services”; the two “are very similar, but they differ in coverage, '
                                  'definitions, and in timing of revisions” [[bea-ch8]].']),
                                ('Changing now',
                                 ['Starting in January 2027 the release will be published in HTML only, without a '
                                  'PDF version [[bea-tgs]]. With the January 2027 report (released March 9, 2027), '
                                  'BEA and Census will add monthly detail on services by type and reorganize the '
                                  'tables [[bea-trade-oct26]].'])],
                   'pending': ['Census Bureau documentation on the reliability of the monthly goods data (the '
                               'release marks statistical significance as “not applicable or not measurable”; '
                               'Census’s explanation not yet saved).',
                               'Census methodology for low-value shipment estimates (the guide notes thresholds '
                               'such as $2,500 per Schedule B number for exports; details not yet summarized).'],
                   'links': [('BEA: International Trade in Goods and Services',
                              'https://www.bea.gov/data/intl-trade-investment/international-trade-goods-and-services'),
                             ('Census Bureau: U.S. International Trade in Goods and Services (FT-900)',
                              'https://www.census.gov/foreign-trade/Press-Release/current_press_release/index.html'),
                             ('Census Bureau: Guide to International Trade Statistics',
                              'https://www.census.gov/foreign-trade/guide/index.html'),
                             ('Census Bureau: release schedule',
                              'https://www.census.gov/foreign-trade/reference/release_schedule.html')],
                   'course': [('macro',
                               10,
                               'The International Trade and Capital Flows',
                               '10.1',
                               '10-1-measuring-trade-balances',
                               'Measuring Trade Balances')]},
 'current-account': {'fred': ['IEABC'],
                     'numbers': [{'label': 'Current account balance (quarterly, seasonally adjusted; negative = '
                                           'deficit)',
                                  'series': 'IEABC',
                                  'fmt': 'usd_mil',
                                  'change': 'abs'}],
                     'chart': {'title': 'U.S. current account balance',
                               'fmt': 'usd_mil',
                               'zero': True,
                               'note': 'Quarterly, not at an annual rate.',
                               'source': 'BEA via FRED',
                               'series': [{'id': 'IEABC', 'label': 'Current account balance'}]},
                     'what': {'definition': 'The current-account balance is “the featured net measure in the ITAs '
                                            'of transactions between the United States and the rest of the world” '
                                            '[[bea-iea-cm]]. The current account covers transactions between U.S. '
                                            'residents and nonresidents in goods, services, primary income and '
                                            'secondary income [[bea-iea-cm]].',
                              'formula': 'Current-account balance = (exports of goods and services + income '
                                         'receipts) − (imports of goods and services + income payments); positive '
                                         '= surplus, negative = deficit [[bea-iea-cm]]',
                              'why': 'A current-account deficit means the country is borrowing from (or selling '
                                     'assets to) the rest of the world to pay for what it buys beyond what it '
                                     'earns.'},
                     'glance': [('Who produces it',
                                 'U.S. Bureau of Economic Analysis, in the International Transactions Accounts '
                                 '(ITAs) [[bea-iea-cm]]'),
                                ('Data source',
                                 'BEA surveys, Census Bureau trade data and the Treasury International Capital '
                                 'system, among others [[bea-iea-cm]]'),
                                ('How often',
                                 'Quarterly, in March, June, September and December, about 85 days after the '
                                 'quarter ends [[bea-iea-cm]]'),
                                ('Released',
                                 '8:30 a.m.; third-quarter 2026 data came out December 18, 2026; next release '
                                 'March 24, 2027 [[bea-ita-q326]]')],
                     'measured': [('What the ITAs are',
                                   ['The ITAs are “a quarterly statistical summary produced by the U.S. Bureau of '
                                    'Economic Analysis of transactions between U.S. residents and nonresidents” '
                                    '[[bea-iea-cm]]. They consist of the current account, the capital account and '
                                    'the financial account, plus a statistical discrepancy and several balances '
                                    '[[bea-iea-cm]]. The quarterly current-account balance is a Principal Federal '
                                    'Economic Indicator [[bea-iea-cm]].',
                                    'Figures are in current dollars and are available with and without seasonal '
                                    'adjustment; annual figures are the sum of the four quarters [[bea-iea-cm]].']),
                                  ('Where the data come from',
                                   ['Most source data come from collection programs of BEA, the Treasury '
                                    'Department and the Census Bureau, supplemented by other agencies, foreign '
                                    'statistical agencies and central banks, and private sources [[bea-iea-cm]]. '
                                    'Census trade-in-goods records are a key example of administrative data '
                                    '[[bea-iea-cm]]. Some sources arrive with a lag, so BEA “projects” the most '
                                    'recent quarters [[bea-iea-cm]].']),
                                  ('How it is financed',
                                   ['The combined current- and capital-account balance measures U.S. net lending '
                                    'to, or net borrowing from, the rest of the world; the terminology reflects '
                                    '“the accounting identity that deficits in the current and capital accounts '
                                    'must be financed by inflows of borrowing from abroad” [[bea-iea-cm]]. In '
                                    'principle the financial account gives the same answer; in practice the two '
                                    'differ by the statistical discrepancy [[bea-iea-cm]].',
                                    'In practice, the quarterly balances on goods and services, goods, and '
                                    'secondary income have been in deficit, and those on services and primary '
                                    'income in surplus, “since 1999 or earlier” [[bea-iea-cm]].']),
                                  ('Timing and revisions',
                                   ['First estimates are released “approximately 85 days after the end of the '
                                    'reference quarter” and revised the following quarter [[bea-iea-cm]]. Annual '
                                    'updates each June reopen at least the prior 3 years of unadjusted data and at '
                                    'least 5 years of seasonal adjustments [[bea-iea-cm]].']),
                                  ('Relationship to GDP accounts and international standards',
                                   ['The NIPAs take exports, imports and income flows from the ITAs; adjustments '
                                    'made before they are incorporated “are generally small,” the largest being '
                                    'for territorial coverage and nonmonetary gold [[bea-iea-cm]]. The ITAs '
                                    'document departures from the IMF’s <em>Balance of Payments and International '
                                    'Investment Position Manual, Sixth Edition</em> (BPM6) [[bea-iea-cm]].']),
                                  ('Changing now',
                                   ['Starting in March 2027, BEA will publish this news release in HTML only '
                                    '[[bea-ita]].'])],
                     'pending': ['Definitional differences for country comparisons (other countries’ current '
                                 'accounts under BPM6) — to be added with the international comparison.'],
                     'links': [('BEA: International Transactions',
                                'https://www.bea.gov/data/intl-trade-investment/international-transactions'),
                               ('BEA: U.S. International Economic Accounts: Concepts and Methods',
                                'https://www.bea.gov/resources/methodologies/us-international-economic-accounts-concepts-methods'),
                               ('BEA: release schedule', 'https://www.bea.gov/news/schedule')],
                     'course': [('macro',
                                 10,
                                 'The International Trade and Capital Flows',
                                 '10.1',
                                 '10-1-measuring-trade-balances',
                                 'Measuring Trade Balances (the current account)'),
                                ('macro',
                                 10,
                                 'The International Trade and Capital Flows',
                                 '10.3',
                                 '10-3-trade-balances-and-flows-of-financial-capital',
                                 'Trade Balances and Flows of Financial Capital')]},
 'money-supply': {'fred': ['M2SL', 'M1SL'],
                  'numbers': [{'label': 'M2 money stock', 'series': 'M2SL', 'fmt': 'usd_tril', 'change': 'pct'},
                              {'label': 'M2 growth from a year earlier',
                               'series': 'M2SL',
                               'fmt': 'pct1',
                               'change': 'pp',
                               'transform': 'yoy'},
                              {'label': 'M1 money stock', 'series': 'M1SL', 'fmt': 'usd_tril', 'change': 'pct'}],
                  'chart': {'title': 'M1 and M2 money stock',
                            'fmt': 'usd_tril',
                            'zero': False,
                            'note': 'M1 jumps in May 2020 because savings deposits were moved into it (a '
                                    'definitional break, not new money).',
                            'source': 'Federal Reserve H.6 via FRED',
                            'series': [{'id': 'M2SL', 'label': 'M2'}, {'id': 'M1SL', 'label': 'M1'}]},
                  'what': {'definition': 'The money supply is the total amount of money—cash, coins, and balances '
                                         'in bank accounts—in circulation [[fed-faq-money]]. The Federal Reserve’s '
                                         'two headline measures are <strong>M1</strong> and <strong>M2</strong>, '
                                         'progressively more inclusive measures of money: M1 is included in M2 '
                                         '[[fed-h6-about]].',
                           'formula': 'M1 = currency + demand deposits + other liquid deposits (checkable deposits '
                                      'and savings deposits, including money market deposit accounts) [[fed-h6]]. '
                                      'M2 = M1 + small-denomination time deposits (under $100,000) + retail money '
                                      'market funds − IRA and Keogh account balances [[fed-h6]].',
                           'why': 'Money is what people use to buy things, so how much of it there is—and how fast '
                                  'it grows—is one of the basic numbers in any discussion of banks, inflation and '
                                  'monetary policy.'},
                  'glance': [('Who produces it',
                              'The Federal Reserve Board, in its H.6 “Money Stock Measures” release '
                              '[[fed-faq-money]]'),
                             ('How often',
                              'Monthly [[fed-h6-about]], on the fourth Tuesday of the month, generally at 1 p.m. '
                              '[[fed-h6-qa]]'),
                             ('What you get',
                              'Monthly averages, seasonally adjusted and not seasonally adjusted, for the most '
                              'recent 17 months [[fed-h6-qa]]'),
                             ('History', 'Monthly average data back to January 1959 [[fed-h6-about]]'),
                             ('Big break',
                              'May 2020: savings deposits moved into M1, a jump of about $11.2 trillion; M2 '
                              'unchanged [[fed-h6-qa]]')],
                  'measured': [('What is in M1 and M2',
                                ['M1 consists of the most liquid forms of money, namely currency, demand deposits, '
                                 'and other liquid deposits [[fed-h6-about]]. Currency means currency outside the '
                                 'U.S. Treasury, Federal Reserve Banks, and the vaults of depository institutions '
                                 '[[fed-h6]]. Other liquid deposits are other checkable deposits (NOW and ATS '
                                 'accounts, credit union share drafts, demand deposits at thrifts) plus savings '
                                 'deposits, including money market deposit accounts [[fed-h6]].',
                                 'The non-M1 parts of M2 are small-denomination time deposits and retail money '
                                 'market funds [[fed-h6-about]]. Small-denomination time deposits are those in '
                                 'amounts of less than $100,000 [[fed-h6]]. IRA and Keogh retirement balances are '
                                 'subtracted because the Fed excludes deposits that are not liquid, such as IRAs '
                                 'with large penalties for early withdrawal [[fed-h6-qa]]. Measures of the money '
                                 'stock also exclude deposits denominated in foreign currencies [[fed-h6-qa]].']),
                               ('The May 2020 break in M1',
                                ['In 2020 the Board cut reserve requirement ratios to 0 percent, effective March '
                                 '26, 2020, and on April 24, 2020, deleted the six-per-month transfer limit on '
                                 'savings deposits from Regulation D [[fed-h6-qa]]. That gave savings deposits the '
                                 'same liquidity characteristics as checkable deposits, so the Fed now counts them '
                                 'as transaction accounts in M1 [[fed-h6-qa]].',
                                 'The change was applied back to May 2020 and causes a series break: beginning '
                                 'with the May 2020 observation, M1 rises by the size of savings deposits, '
                                 'approximately $11.2 trillion, while M2 is unchanged [[fed-h6-qa]]. '
                                 '<strong>Compare M1 before and after May 2020 with care</strong>; M2 has no such '
                                 'break.']),
                               ('Seasonal adjustment',
                                ['Seasonally adjusted M1 is the sum of currency, demand deposits, and other liquid '
                                 'deposits, each seasonally adjusted separately [[fed-h6]]. Seasonally adjusted M2 '
                                 'adds separately adjusted small time deposits and retail money funds to adjusted '
                                 'M1, then subtracts IRA and Keogh balances that are not seasonally adjusted '
                                 '[[fed-h6]]; the Fed tested those balances and found no seasonal patterns '
                                 'requiring adjustment [[fed-h6-qa]].']),
                               ('Timing and frequency',
                                ['Since February 2021 the H.6 has been published monthly rather than weekly, with '
                                 'monthly averages only on the release itself; it no longer shows growth rates '
                                 '[[fed-h6-qa]]. It comes out on the fourth Tuesday of every month, generally at 1 '
                                 'p.m. [[fed-h6-qa]]. Weekly averages that are not seasonally adjusted are still '
                                 'produced as data (not on the release itself), but weekly seasonally adjusted '
                                 'data end with the week ending February 1, 2021 [[fed-h6-about]].']),
                               ('Revisions',
                                ['Effective July 28, 2026, the Fed began subtracting IRA and Keogh balances from '
                                 'M2 as a whole instead of from its time-deposit and money-fund components '
                                 '[[fed-h6-qa]]; the change was applied back to the start of each series, left not '
                                 'seasonally adjusted M2 unchanged, and caused minor revisions to seasonally '
                                 'adjusted M2 [[fed-h6-qa]].']),
                               ('How the Fed uses it',
                                ['Over some periods, money supply measures have shown close relationships with '
                                 'nominal GDP and the price level; the FOMC reviews money supply data, but they '
                                 'are just part of a wide array of data policymakers review [[fed-faq-money]].'])],
                  'pending': ['Which regulatory reports supply the weekly deposit data behind M1 and M2 (the saved '
                              'H.6 pages name only the Call Report, for IRA/Keogh balances, and the FR 2915, for '
                              'foreign-currency deposits).',
                              'When and why M3 was discontinued (the H.6 About page links a “Discontinuance of M3” '
                              'notice that was not downloaded).',
                              'How the seasonal factors are estimated (method and how often they are revised).',
                              'Size of typical monthly revisions to M1 and M2.'],
                  'links': [('Federal Reserve Board: H.6 Money Stock Measures',
                             'https://www.federalreserve.gov/releases/h6/current/default.htm'),
                            ('Federal Reserve Board: H.6 Technical Q&As',
                             'https://www.federalreserve.gov/releases/h6/h6_technical_qa.htm'),
                            ('Federal Reserve Board FAQ: What is the money supply?',
                             'https://www.federalreserve.gov/faqs/money_12845.htm')],
                  'course': [('macro',
                              14,
                              'Money and Banking',
                              '14.2',
                              '14-2-measuring-money-currency-m1-and-m2',
                              'Measuring Money: Currency, M1, and M2'),
                             ('macro',
                              14,
                              'Money and Banking',
                              '14.4',
                              '14-4-how-banks-create-money',
                              'How Banks Create Money')]},
 'monetary-base': {'fred': ['BOGMBASE'],
                   'numbers': [{'label': 'Monetary base', 'series': 'BOGMBASE', 'fmt': 'usd_mil', 'change': 'pct'}],
                   'chart': {'title': 'Monetary base',
                             'fmt': 'usd_mil',
                             'zero': True,
                             'note': '',
                             'source': 'Federal Reserve via FRED',
                             'series': [{'id': 'BOGMBASE', 'label': 'Monetary base'}]},
                   'what': {'definition': 'The monetary base is the sum of currency in circulation and reserve '
                                          'balances—the deposits banks and other depository institutions hold in '
                                          'their accounts at the Federal Reserve [[fed-faq-money]].',
                            'formula': 'Monetary base = currency in circulation + reserve balances [[fed-h6]]',
                            'why': 'The monetary base is the part of the money supply the central bank creates '
                                   'directly, so it shows the Fed’s own balance sheet at work.'},
                   'glance': [('Who produces it',
                               'The Federal Reserve Board; published on the H.6 release since September 2020, '
                               'after the H.3 release ended [[fed-h3-about]]'),
                              ('How often',
                               'Monthly averages on the H.6 [[fed-h6-about]], not seasonally adjusted '
                               '[[fed-h6-qa]]'),
                              ('Weekly view',
                               'The H.4.1 balance-sheet release, typically Thursday around 4:30 p.m. '
                               '[[fed-h41-about]]')],
                   'measured': [('The two pieces',
                                 ['<strong>Currency in circulation</strong> is Federal Reserve notes and coin '
                                  'outside the U.S. Treasury and Federal Reserve Banks [[fed-h6]]. <strong>Reserve '
                                  'balances</strong> are balances held by depository institutions in master '
                                  'accounts and excess balance accounts at Federal Reserve Banks [[fed-h6]].']),
                                ('From H.3 to H.6',
                                 ['The monetary base used to be published weekly on the H.3 release, alongside '
                                  'data on required and total reserves [[fed-h3-about]]. When the Board cut '
                                  'reserve requirement ratios to 0 percent, effective March 26, 2020, many H.3 '
                                  'items went to zero, so the Board moved the remaining relevant items onto the '
                                  'H.6 [[fed-h6-qa]]. The last H.3 was published on September 17, 2020, and the '
                                  'items were consolidated onto the H.6 as of September 24, 2020 [[fed-h3-about]]. '
                                  'The monetary base and nonborrowed reserves remain relevant concepts after the '
                                  'elimination of reserve requirements [[fed-h6-qa]].',
                                  'On the H.6, the consolidated H.3 items are available only on a not seasonally '
                                  'adjusted basis [[fed-h6-qa]].']),
                                ('Weekly detail: the H.4.1',
                                 ['The H.4.1, “Factors Affecting Reserve Balances of Depository Institutions and '
                                  'Condition Statement of Federal Reserve Banks,” is typically published Thursday '
                                  'afternoon around 4:30 p.m. [[fed-h41-about]]. It presents a consolidated '
                                  'balance sheet for all 12 Reserve Banks and the factors affecting reserve '
                                  'balances [[fed-h41-about]], ending with reserve balances with Federal Reserve '
                                  'Banks [[fed-h41]].'])],
                   'pending': ['Whether monetary base history before 2020 (when it was built on the H.3 from '
                               '“total balances maintained”) was restated to the current definition, and whether '
                               'the H.3-era series carried break adjustments.',
                               'Exact relationship between the H.6 monthly monetary base and the weekly H.4.1 '
                               'figures.'],
                   'links': [('Federal Reserve Board: H.6 (includes the monetary base)',
                              'https://www.federalreserve.gov/releases/h6/current/default.htm'),
                             ('Federal Reserve Board: H.3 notice of consolidation',
                              'https://www.federalreserve.gov/releases/h3/about.htm'),
                             ('Federal Reserve Board: H.4.1 Factors Affecting Reserve Balances',
                              'https://www.federalreserve.gov/releases/h41/current/default.htm')],
                   'course': [('macro',
                               15,
                               'Monetary Policy and Bank Regulation',
                               '15.3',
                               '15-3-how-a-central-bank-executes-monetary-policy',
                               'How a Central Bank Executes Monetary Policy'),
                              ('macro',
                               14,
                               'Money and Banking',
                               '14.4',
                               '14-4-how-banks-create-money',
                               'How Banks Create Money')]},
 'treasury-yields': {'fred': ['DGS10', 'DGS2', 'DGS3MO', 'GS10', 'GS2', 'TB3MS'],
                     'numbers': [{'label': '10-year Treasury yield (daily)',
                                  'series': 'DGS10',
                                  'fmt': 'pct2',
                                  'change': 'pp'},
                                 {'label': '2-year Treasury yield (daily)',
                                  'series': 'DGS2',
                                  'fmt': 'pct2',
                                  'change': 'pp'},
                                 {'label': '3-month Treasury yield (daily)',
                                  'series': 'DGS3MO',
                                  'fmt': 'pct2',
                                  'change': 'pp'}],
                     'chart': {'title': 'Treasury yields',
                               'fmt': 'pct2',
                               'zero': True,
                               'note': 'Monthly averages. The 3-month line is the Treasury bill secondary-market '
                                       'rate (TB3MS).',
                               'source': 'Federal Reserve H.15 via FRED',
                               'series': [{'id': 'GS10', 'label': '10-year'},
                                          {'id': 'GS2', 'label': '2-year'},
                                          {'id': 'TB3MS', 'label': '3-month bill'}]},
                     'what': {'definition': 'Treasury yields are market yields on actively traded U.S. Treasury '
                                            'securities [[fed-h15]]. The Federal Reserve’s H.15 release reports '
                                            '“constant maturity” yields, read from a daily yield curve at fixed '
                                            'maturities such as 2 and 10 years [[fed-h15]].',
                              'formula': 'Constant-maturity yield = the yield read off the daily Treasury yield '
                                         'curve at a fixed maturity, so a 10-year yield exists even if no '
                                         'outstanding security has exactly 10 years left [[fed-h15]].',
                              'why': 'Treasury yields are the benchmark for borrowing costs across the economy, '
                                     'from mortgages to business loans, and they show what markets expect for '
                                     'interest rates and inflation.'},
                     'glance': [('Who produces it',
                                 'The U.S. Treasury computes the constant-maturity yields [[fed-h15]]; the Federal '
                                 'Reserve Board republishes them in H.15 Selected Interest Rates [[fed-h15]]'),
                                ('Underlying prices',
                                 'Closing bid yields on actively traded Treasury securities, from quotations '
                                 'obtained by the Federal Reserve Bank of New York [[fed-h15]]'),
                                ('How often',
                                 'Daily; H.15 is posted Monday through Friday at 4:15 p.m. [[fed-h15]]'),
                                ('Maturities',
                                 '1, 3 and 6 months and 1, 2, 3, 5, 7, 10, 20 and 30 years [[fed-h15]]'),
                                ('Curve method',
                                 'Par yield curve fitted with a monotone convex method, since December 6, 2021 '
                                 '[[treas-yc-method]]'),
                                ('Inputs',
                                 'Indicative bid-side price quotes for the most recently auctioned securities, '
                                 'obtained by the New York Fed at or near 3:30 p.m. [[treas-yc-method]]'),
                                ('Published', 'Usually by 6:00 p.m. ET each trading day [[treas-yc-method]]')],
                     'measured': [('Where the numbers come from',
                                   ['Yields on Treasury nominal securities at “constant maturity” are interpolated '
                                    'by the U.S. Treasury from the daily yield curve for non-inflation-indexed '
                                    'Treasury securities [[fed-h15]]. The curve is based on closing market bid '
                                    'yields on actively traded Treasury securities in the over-the-counter market, '
                                    'calculated from composites of quotations obtained by the Federal Reserve Bank '
                                    'of New York [[fed-h15]]. The H.15 footnote gives the source as the U.S. '
                                    'Treasury [[fed-h15]].',
                                    'H.15 also reports Treasury bill rates in the secondary market, on a discount '
                                    'basis [[fed-h15]]—a different measure from the constant-maturity 3-month '
                                    'yield. Inflation-indexed (TIPS) yields are read from a separate curve at 5, '
                                    '7, 10, 20 and 30 years [[fed-h15]].']),
                                  ('Daily, weekly and monthly figures',
                                   ['The H.15 is posted daily Monday through Friday at 4:15 p.m., and not on '
                                    'holidays [[fed-h15]]. Weekly, monthly and annual rates are averages of '
                                    'business days unless otherwise noted [[fed-h15]]; monthly averages are posted '
                                    'on the first business day after the end of the month [[fed-h15-qa]].']),
                                  ('A gap in the 30-year series',
                                   ['The 30-year constant maturity series was discontinued on February 18, 2002, '
                                    'and reintroduced on February 9, 2006 [[fed-h15]].']),
                                  ('How the Treasury builds its yield curve',
                                   ['The Treasury’s official yield curve is a <strong>par yield curve</strong> '
                                    'derived using a monotone convex method [[treas-yc-method]]. Its inputs are '
                                    'indicative, bid-side market price quotations—not actual transactions—for the '
                                    'most recently auctioned securities, obtained by the Federal Reserve Bank of '
                                    'New York at or near 3:30 p.m. each trading day [[treas-yc-method]]. The '
                                    'current inputs are the most recently auctioned 4-, 6-, 8-, 13-, 17-, 26- and '
                                    '52-week bills, 2-, 3-, 5-, 7- and 10-year notes, and 20- and 30-year bonds '
                                    '[[treas-yc-method]].',
                                    'The monotone convex method replaced the earlier quasi-cubic hermite spline '
                                    'method as of December 6, 2021 [[treas-yc-method]]. Yield curve rates are '
                                    'usually posted by 6:00 p.m. Eastern Time each trading day '
                                    '[[treas-yc-method]].']),
                                  ('What a constant-maturity yield is',
                                   ['Constant-maturity (CMT) yields are read from fixed maturity points on the par '
                                    'yield curve, so they may not match the exact yield on any one security '
                                    '[[treas-ir-faq]]. The 20-year CMT, for example, is the par yield for a new '
                                    'theoretical 20-year bond on that date [[treas-ir-faq]].',
                                    'CMT yields are “bond-equivalent” yields for securities paying semiannual '
                                    'interest, on a simple annualized basis—not annual percentage yields (APY) '
                                    'that include compounding [[treas-ir-faq]]. To convert: APY = (1 + I/2)² − 1, '
                                    'so an 8.00 percent CMT yield is an APY of 8.16 percent [[treas-ir-faq]].',
                                    'The Treasury publishes only daily yields; weekly, monthly and annual averages '
                                    'come from the Federal Reserve’s H.15 release [[treas-ir-faq]].']),
                                  ('The 30-year gap, from Treasury’s side',
                                   ['Treasury stopped publishing the 30-year constant maturity series on February '
                                    '18, 2002, and resumed it on February 9, 2006; for that period it publishes an '
                                    'adjustment factor that can be added to the 20-year rate to estimate a 30-year '
                                    'rate [[treas-irs]].']),
                                  ('Not a forecast',
                                   ['Treasury says the par yield curve and CMT rates merely indicate what rates '
                                    'were in the past and what they are now, and that it does not project future '
                                    'interest rates [[treas-ir-faq]].'])],
                     'pending': ['The Treasury’s own description of how it fits the daily yield curve (Treasury’s '
                                 'interest-rate statistics pages, not fetched; outside the allowed hosts).',
                                 'Revision policy for H.15 Treasury yields.',
                                 'How different CMT rates are under the old and new curve methods (Treasury’s '
                                 '“Yield Curve Methodology Change Information sheet” was not downloaded).'],
                     'links': [('Federal Reserve Board: H.15 Selected Interest Rates',
                                'https://www.federalreserve.gov/releases/h15/'),
                               ('Federal Reserve Board: H.15 Technical Q&As',
                                'https://www.federalreserve.gov/releases/h15/h15_technical_qa.htm'),
                               ('U.S. Treasury: Interest Rate Statistics',
                                'https://home.treasury.gov/policy-issues/financing-the-government/interest-rate-statistics'),
                               ('U.S. Treasury: Treasury Yield Curve Methodology',
                                'https://home.treasury.gov/policy-issues/financing-the-government/interest-rate-statistics/treasury-yield-curve-methodology'),
                               ('U.S. Treasury: Interest Rates FAQs',
                                'https://home.treasury.gov/policy-issues/financing-the-government/interest-rate-statistics/interest-rates-frequently-asked-questions')],
                     'course': [('macro',
                                 15,
                                 'Monetary Policy and Bank Regulation',
                                 '15.4',
                                 '15-4-monetary-policy-and-economic-outcomes',
                                 'Monetary Policy and Economic Outcomes'),
                                ('macro',
                                 15,
                                 'Monetary Policy and Bank Regulation',
                                 '15.3',
                                 '15-3-how-a-central-bank-executes-monetary-policy',
                                 'How a Central Bank Executes Monetary Policy (quantitative easing and long-term '
                                 'rates)')]},
 'yield-curve': {'fred': ['T10Y2Y', 'T10Y3M', 'T10Y2YM', 'T10Y3MM'],
                 'numbers': [{'label': '10-year minus 2-year (percentage points)',
                              'series': 'T10Y2Y',
                              'fmt': 'pct2',
                              'change': 'pp'},
                             {'label': '10-year minus 3-month (percentage points)',
                              'series': 'T10Y3M',
                              'fmt': 'pct2',
                              'change': 'pp'}],
                 'chart': {'title': 'Yield curve spreads',
                           'fmt': 'pct2',
                           'zero': True,
                           'note': 'Monthly. Values are percentage-point gaps between yields; below zero means the '
                                   'curve is inverted.',
                           'source': 'FRED, from Federal Reserve H.15 yields',
                           'series': [{'id': 'T10Y2YM', 'label': '10-year minus 2-year'},
                                      {'id': 'T10Y3MM', 'label': '10-year minus 3-month'}]},
                 'what': {'definition': 'The yield curve relates the yield on a Treasury security to its time to '
                                        'maturity [[fed-h15]]. This page summarizes it with two '
                                        '<strong>spreads</strong>: the 10-year yield minus a shorter yield (2-year '
                                        'or 3-month), all taken from the constant-maturity yields on the H.15 '
                                        '[[fed-h15]].',
                          'formula': '10-year minus 2-year spread = 10-year yield − 2-year yield; 10-year minus '
                                     '3-month spread = 10-year yield − 3-month yield (percentage points). A '
                                     'negative spread means short-term yields are above long-term yields.',
                          'why': 'The slope of the yield curve sums up what markets expect for interest rates and '
                                 'growth, which is why it is watched as a possible early warning of recession.'},
                 'glance': [('Built from',
                             'Treasury constant-maturity yields on the Federal Reserve’s H.15 release, which come '
                             'from the U.S. Treasury [[fed-h15]]'),
                            ('FRED spreads',
                             'T10Y2Y and T10Y3M are computed by the St. Louis Fed from Treasury data, daily '
                             '[[fed-fred-t10y2y]] [[fed-fred-t10y3m]]'),
                            ('Research link',
                             'New York Fed research found the 10-year minus 3-month spread useful for predicting '
                             'recessions two to six quarters ahead [[fed-ny-yc1996]]')],
                 'measured': [('How the spreads are built',
                               ['Each point on the curve is a constant-maturity yield, read from the daily '
                                'Treasury yield curve at a fixed maturity [[fed-h15]]. FRED’s T10Y2Y is the spread '
                                'between the 10-year and 2-year Treasury constant maturities, and T10Y3M between '
                                'the 10-year and 3-month [[fed-fred-t10y2y]] [[fed-fred-t10y3m]]. Since June 21, '
                                '2019, FRED takes the underlying Treasury data directly from the U.S. Treasury '
                                'Department [[fed-fred-t10y2y]].']),
                              ('Why economists watch it',
                               ['In a 1996 New York Fed study, Arturo Estrella and Frederic Mishkin called the '
                                'spread between the ten-year Treasury note and the three-month Treasury bill a '
                                'valuable forecasting tool that significantly outperformed other financial and '
                                'macroeconomic indicators in predicting recessions two to six quarters ahead '
                                '[[fed-ny-yc1996]]. Their probit model put the probability of recession four '
                                'quarters later at 50 percent when the spread averaged −0.82 percentage points '
                                'over a quarter [[fed-ny-yc1996]].',
                                'The model was estimated on data from 1960 to 1995 [[fed-ny-yc1996]]; it is '
                                'research, not an official Federal Reserve forecast.'])],
                 'pending': ['The New York Fed’s current yield-curve recession-probability model and FAQ '
                             '(newyorkfed.org/research/capital_markets/ycfaq): the page loads its content with '
                             'JavaScript and the text could not be saved.',
                             'Any Federal Reserve Board documentation of the 10-year minus 2-year spread '
                             'specifically.'],
                 'links': [('Federal Reserve Board: H.15 Selected Interest Rates',
                            'https://www.federalreserve.gov/releases/h15/'),
                           ('New York Fed: The Yield Curve as a Leading Indicator',
                            'https://www.newyorkfed.org/research/capital_markets/ycfaq'),
                           ('New York Fed: The Yield Curve as a Predictor of U.S. Recessions (1996)',
                            'https://www.newyorkfed.org/medialibrary/media/research/current_issues/ci2-7.pdf')],
                 'course': [('macro',
                             15,
                             'Monetary Policy and Bank Regulation',
                             '15.4',
                             '15-4-monetary-policy-and-economic-outcomes',
                             'Monetary Policy and Economic Outcomes (the textbook does not cover the yield curve '
                             'by name)')]},
 'mortgage-rates': {'fred': ['MORTGAGE30US', 'MORTGAGE15US'],
                    'numbers': [{'label': '30-year fixed mortgage rate (weekly)',
                                 'series': 'MORTGAGE30US',
                                 'fmt': 'pct2',
                                 'change': 'pp'},
                                {'label': '15-year fixed mortgage rate (weekly)',
                                 'series': 'MORTGAGE15US',
                                 'fmt': 'pct2',
                                 'change': 'pp'}],
                    'chart': {'title': 'Mortgage rates',
                              'fmt': 'pct2',
                              'zero': True,
                              'note': 'Weekly.',
                              'source': 'Freddie Mac Primary Mortgage Market Survey via FRED',
                              'series': [{'id': 'MORTGAGE30US', 'label': '30-year fixed'},
                                         {'id': 'MORTGAGE15US', 'label': '15-year fixed'}]},
                    'what': {'definition': 'Average rates on 30-year and 15-year fixed-rate home mortgages from '
                                           'Freddie Mac’s <strong>Primary Mortgage Market Survey</strong> (PMMS) '
                                           '[[fmac-pmms]]. Despite the name, since November 17, 2022 the PMMS has '
                                           'not surveyed lenders: it averages the rates on loan applications '
                                           'submitted to Freddie Mac through its Loan Product Advisor (LPA) by '
                                           'lenders across the country [[fmac-pmms]].',
                             'formula': 'Weekly PMMS rate = the national average mortgage rate across all purchase '
                                        'applications that meet the PMMS criteria, for applications from Thursday '
                                        'through Wednesday [[fmac-pmms]].',
                             'why': 'For most households, the mortgage rate is the interest rate that matters '
                                    'most, and it is a main channel through which interest rates affect housing '
                                    'and spending.'},
                    'glance': [('Who produces it', 'Freddie Mac [[fmac-pmms]]'),
                               ('Data source',
                                'Rates on thousands of loan applications submitted through Freddie Mac’s Loan '
                                'Product Advisor [[fmac-pmms]]'),
                               ('Typical loan',
                                'Conventional, conforming home-purchase loan; borrower puts 20% down and has '
                                'excellent credit [[fmac-pmms-2022]]'),
                               ('How often',
                                'Weekly, Thursdays at 12 p.m. ET; Wednesday when Thursday is a U.S. holiday '
                                '[[fmac-pmms]]'),
                               ('History',
                                '30-year rate since April 1971; 15-year rate added in 1991 [[fmac-pmms]]')],
                    'measured': [('Where the numbers come from',
                                  ['Since November 17, 2022, Freddie Mac has used data from its Loan Product '
                                   'Advisor instead of surveying lenders [[fmac-pmms]]. LPA is Freddie Mac’s '
                                   'automated underwriting system [[fmac-pmms-2022]]. The lenders are a mix of '
                                   'credit unions, commercial banks and mortgage lending companies [[fmac-pmms]].',
                                   'Freddie Mac has no rate information when lenders do not intend to sell a loan '
                                   'to the secondary market or do not use LPA [[fmac-pmms-2022]].']),
                                 ('Which loans count',
                                  ['To stay comparable with the old survey, Freddie Mac limits the data to '
                                   'conventional, conforming, fully amortizing home purchase loans for borrowers '
                                   'who put 20% down and have excellent credit [[fmac-pmms-2022]]. In detail: '
                                   'single-family (one to four units), owner-occupied, single-unit properties; '
                                   '30-year or 15-year fixed rates; loan-to-value of 75 to 80 percent; FICO score '
                                   'of 740 or above; loan amounts within the national conforming loan limit; and '
                                   'properties in the lower 48 states or the District of Columbia '
                                   '[[fmac-pmms-2022]].']),
                                 ('Applications, not closed loans',
                                  ['The rate is measured at the application stage, not at origination, so it does '
                                   'not represent the rate when the loan closes, and not all applications are '
                                   'approved [[fmac-pmms-2022]]. Within a week Freddie Mac uses the latest '
                                   'submission for each application, counting existing applicants only when their '
                                   'rate has changed [[fmac-pmms-2022]].',
                                   'Fees and points are no longer published, because LPA does not always require '
                                   'lenders to provide them [[fmac-pmms]].']),
                                 ('Timing',
                                  ['PMMS is published each Thursday at noon ET; when a U.S. holiday falls on a '
                                   'Thursday it publishes on Wednesday [[fmac-pmms]]. The application week runs '
                                   'from 12:00 a.m. ET the prior Thursday through 11:59 p.m. ET Wednesday, so the '
                                   'weekly figure is an average of rates offered Thursday through Wednesday '
                                   '[[fmac-pmms]].']),
                                 ('How the survey changed',
                                  ['When it was launched, the PMMS surveyed lenders on the rates and points for '
                                   'their most popular products, based on first-lien prime conventional conforming '
                                   'home purchase mortgages with a loan-to-value of 80 percent [[fmac-pmms]]. '
                                   'Under the old survey, rates were collected Monday through Wednesday and '
                                   'released Thursdays at 10 a.m. ET [[fmac-pmms-2022]].',
                                   'Freddie Mac rebuilt the series under the new method back to January 2005; from '
                                   '2005 through 2021 the new approach differed from the old survey by about 0.066 '
                                   'percentage points on average for the 30-year rate and about 0.0475 percentage '
                                   'points for the 15-year rate [[fmac-pmms-2022]].',
                                   'Products have changed too: a 1-year adjustable-rate mortgage (ARM) was added '
                                   'in 1984, the 15-year fixed rate in 1991, and a 5/1 hybrid ARM in January 2005; '
                                   'the 1-year ARM was dropped in January 2016, and adjustable rates and fees and '
                                   'points were discontinued in November 2022 [[fmac-pmms]].'])],
                    'pending': ['Whether Freddie Mac revises published weekly rates.',
                                'How the national average weights applications (simple average or otherwise) '
                                'beyond “calculated out of all the selected loan applications.”'],
                    'links': [('Freddie Mac: Mortgage Rates (PMMS) and FAQs', 'https://www.freddiemac.com/pmms'),
                              ('Freddie Mac: Newly Enhanced Mortgage Rate Survey Explained (2022)',
                               'https://www.freddiemac.com/research/insight/20221103-freddie-macs-newly-enhanced-mortgage-rate-survey'),
                              ('FRED: 30-Year Fixed Rate Mortgage Average',
                               'https://fred.stlouisfed.org/series/MORTGAGE30US')],
                    'course': [('macro',
                                15,
                                'Monetary Policy and Bank Regulation',
                                '15.4',
                                '15-4-monetary-policy-and-economic-outcomes',
                                'Monetary Policy and Economic Outcomes'),
                               ('macro',
                                15,
                                'Monetary Policy and Bank Regulation',
                                '15.3',
                                '15-3-how-a-central-bank-executes-monetary-policy',
                                'How a Central Bank Executes Monetary Policy (Fed purchases of mortgage-backed '
                                'securities)')]},
 'bank-lending': {'fred': ['TOTLL'],
                  'numbers': [{'label': 'Loans and leases at commercial banks (weekly)',
                               'series': 'TOTLL',
                               'fmt': 'usd_tril',
                               'change': 'pct'},
                              {'label': 'Growth from a year earlier',
                               'series': 'TOTLL',
                               'fmt': 'pct1',
                               'change': 'pp',
                               'transform': 'yoy'}],
                  'chart': {'title': 'Bank loan growth (52-week change)',
                            'fmt': 'pct1',
                            'zero': True,
                            'note': '',
                            'source': 'Federal Reserve H.8 via FRED',
                            'series': [{'id': 'TOTLL',
                                        'label': 'Loans and leases in bank credit',
                                        'transform': 'yoy'}]},
                  'what': {'definition': 'Bank lending here is <strong>loans and leases in bank credit</strong> at '
                                         'all commercial banks in the United States, from the Federal Reserve’s '
                                         'H.8 release, an estimated weekly aggregated balance sheet for all '
                                         'commercial banks [[fed-h8-about]].',
                           'formula': 'Loans and leases in bank credit = commercial and industrial loans + real '
                                      'estate loans + consumer loans + all other loans and leases (H.8 lines 10, '
                                      '11, 20 and 25) [[fed-h8]]. It is measured before subtracting the allowance '
                                      'for credit losses, and excludes federal funds sold, reverse RPs, loans to '
                                      'commercial banks, and unearned income [[fed-h8]].',
                           'why': 'Banks turn deposits into loans to households and businesses, so lending shows '
                                  'whether credit is flowing to the economy.'},
                  'glance': [('Who produces it', 'The Federal Reserve Board (H.8) [[fed-h8-about]]'),
                             ('Data source',
                              'Weekly FR 2644 reports from a voluntary panel of about 850 banks, plus quarterly '
                              'Call Reports for banks outside the panel [[fed-h8-about]]'),
                             ('How often', 'Weekly, typically by 4:15 p.m. each Friday [[fed-h8-about]]'),
                             ('Coverage',
                              'Commercial banks only; thrifts and credit unions are excluded [[fed-h8-about]]')],
                  'measured': [('Where the data come from',
                                ['The H.8 estimates are primarily based on the FR 2644 form, reported weekly by a '
                                 'voluntary panel of 850 domestically chartered banks and foreign-related '
                                 'institutions, and on quarterly Call Reports for banks not in the panel '
                                 '[[fed-h8-about]]. Reporting banks consistently represent around 90 percent of '
                                 'commercial bank assets in the U.S. [[fed-h8-about]]. Each panel bank carries a '
                                 'weight representing similar banks not in the panel, and the weights are updated '
                                 '(“benchmarked”) when new Call Report data arrive [[fed-h8-qa]].',
                                 'The universe excludes thrifts such as savings banks and savings and loan '
                                 'associations, credit unions, and consumer finance companies [[fed-h8-about]]. '
                                 'The underlying weekly collection is the Fed’s oldest, begun in response to the '
                                 'needs of World War I [[fed-h8-about]].']),
                               ('Weekly and monthly figures',
                                ['Weekly levels are estimates as of close of business Wednesday; monthly levels '
                                 'are pro rata averages of the weekly data [[fed-h8-about]]. Percent changes are '
                                 'at annualized rates and are adjusted to remove the effects of large nonbank '
                                 'structure activity and accounting rule changes [[fed-h8-about]].',
                                 'Both seasonally adjusted and not seasonally adjusted data are published, and '
                                 'seasonal factors are updated once per year [[fed-h8-about]]. Seasonal adjustment '
                                 'uses the Census Bureau’s X-13ARIMA-SEATS program in a two-stage '
                                 'monthly-then-weekly procedure [[fed-h8-qa]].']),
                               ('Revisions',
                                ['Past weekly figures change when the data are benchmarked to new Call Reports, '
                                 'which happens quarterly [[fed-h8-qa]]. The release says when data have been '
                                 'benchmarked; the December 18, 2026 release was benchmarked through the September '
                                 '2026 Call Report [[fed-h8]].'])],
                  'pending': ['How large benchmark revisions to total loans and leases typically are.',
                              'How the H.8 loan totals compare with other lending measures (e.g., the Financial '
                              'Accounts Z.1) — the H.8 Q&A addresses coverage, but the comparison was not '
                              'summarized here.'],
                  'links': [('Federal Reserve Board: H.8 Assets and Liabilities of Commercial Banks',
                             'https://www.federalreserve.gov/releases/h8/current/default.htm'),
                            ('Federal Reserve Board: H.8 About',
                             'https://www.federalreserve.gov/releases/h8/about.htm'),
                            ('Federal Reserve Board: H.8 Technical Q&As',
                             'https://www.federalreserve.gov/releases/h8/h8_technical_qa.html')],
                  'course': [('macro',
                              14,
                              'Money and Banking',
                              '14.3',
                              '14-3-the-role-of-banks',
                              'The Role of Banks'),
                             ('macro',
                              14,
                              'Money and Banking',
                              '14.4',
                              '14-4-how-banks-create-money',
                              'How Banks Create Money')]},
 'industrial-production': {'fred': ['INDPRO', 'TCU'],
                           'numbers': [{'label': 'Industrial production index (2017 = 100)',
                                        'series': 'INDPRO',
                                        'fmt': 'index1',
                                        'change': 'pct'},
                                       {'label': 'Capacity utilization, total industry',
                                        'series': 'TCU',
                                        'fmt': 'pct1',
                                        'change': 'pp'}],
                           'chart': {'title': 'Industrial production index',
                                     'fmt': 'index1',
                                     'zero': False,
                                     'note': '',
                                     'source': 'Federal Reserve G.17 via FRED',
                                     'series': [{'id': 'INDPRO', 'label': 'Industrial production (2017 = 100)'}]},
                           'what': {'definition': 'The industrial production index measures the real output of '
                                                  'manufacturing, mining, and electric and gas utilities '
                                                  '[[fed-g17-about]]. <strong>Capacity utilization</strong> is '
                                                  'that output as a percentage of capacity, an estimate of '
                                                  'sustainable potential output [[fed-g17-about]].',
                                    'formula': 'Capacity utilization (%) = seasonally adjusted output index ÷ '
                                               'capacity index × 100 [[fed-g17-about]]. The production index is '
                                               'expressed as a percentage of real output in 2022 '
                                               '[[fed-g17-about]].',
                                    'why': 'Factories, mines and utilities rise and fall sharply with the business '
                                           'cycle, and utilization shows how close the industrial economy is to '
                                           'running flat out.'},
                           'glance': [('Who produces it',
                                       'The Federal Reserve Board, release G.17 [[fed-g17-about]]'),
                                      ('How often',
                                       'Monthly, around the middle of the month [[fed-g17-about]]; first estimate '
                                       'around the 15th of the following month [[fed-g17-ipnotes]]'),
                                      ('Base year', '2022 = 100 [[fed-g17-about]]'),
                                      ('Revisions',
                                       'Revised in each of the next five months, plus an annual revision '
                                       '[[fed-g17-ipnotes]] [[fed-g17]]'),
                                      ('Next releases',
                                       'January 15, February 17 and March 15, 2027 [[fed-g17-dates]]')],
                           'measured': [('What it covers',
                                         ['The industrial sector, as the Fed defines it, is manufacturing, mining, '
                                          'and electric and gas utilities [[fed-g17]]. Manufacturing includes the '
                                          'NAICS manufacturing industries plus logging and newspaper, periodical, '
                                          'book, and directory publishing, which were historically treated as '
                                          'manufacturing [[fed-g17]]. The industrial sector, together with '
                                          'construction, accounts for the bulk of the variation in national output '
                                          'over the course of the business cycle [[fed-g17-about]].']),
                                        ('Where the data come from',
                                         ['Monthly indexes are built from two types of source data: output '
                                          'measured in physical units, such as tons of steel or barrels of oil, '
                                          'and data on inputs, from which output is inferred [[fed-g17-ipnotes]]. '
                                          'When physical product data are not available, output is estimated from '
                                          'production-worker hours [[fed-g17-ipnotes]]. Annual benchmarks come '
                                          'from sources such as Census Bureau surveys of manufacturing, the U.S. '
                                          'Geological Survey’s <em>Minerals Yearbook</em>, and Department of '
                                          'Energy publications [[fed-g17-ipnotes]].']),
                                        ('How it’s calculated',
                                         ['Industry indexes are combined with weights based on value added, using '
                                          'a version of the Fisher-ideal index formula [[fed-g17-ipnotes]]. The '
                                          'index extends back to 1919 and has been a chain-type index since 1972 '
                                          '[[fed-g17-ipnotes]].',
                                          'Capacity indexes aim to capture sustainable maximum output: the '
                                          'greatest output a plant can maintain with a realistic work schedule, '
                                          'normal downtime and enough inputs [[fed-g17-capnotes]]. Capacity is '
                                          'estimated for 86 detailed industries [[fed-g17-capnotes]]. '
                                          'Manufacturing capacity uses data from the Census Bureau’s Quarterly '
                                          'Survey of Plant Capacity Utilization [[fed-g17]].']),
                                        ('Timing and revisions',
                                         ['The first estimate for a month is preliminary and is revised in each of '
                                          'the next five months as more source data arrive; about 81 percent of '
                                          'the source data (by value added) are in hand for the first estimate '
                                          '[[fed-g17-ipnotes]]. From 1987 to 2026 the average revision to the '
                                          'level of total IP between the first and fourth estimates, ignoring '
                                          'sign, was 0.30 percent, and the first estimate showed the same '
                                          'direction of change as the fourth about 85 percent of the time '
                                          '[[fed-g17-ipnotes]].',
                                          'An annual revision incorporates new benchmark data; the latest was '
                                          'published on November 24, 2026, and any change in estimation methods '
                                          'for an industry affected its index from 1972 to the present '
                                          '[[fed-g17]].']),
                                        ('Reading capacity utilization',
                                         ['Over 1972–2025 the average total industry utilization rate was 79.4 '
                                          'percent [[fed-g17-capnotes]]. Plants usually operate well below 100 '
                                          'percent; none of the broad aggregates has ever reached 100 percent, and '
                                          'manufacturing has exceeded 90 percent only in wartime '
                                          '[[fed-g17-capnotes]]. The Fed aims to keep utilization rates consistent '
                                          'over time, and has adjusted them to stay roughly in line with an older '
                                          'survey of large companies; as a result its rates tend to be higher than '
                                          'those in the Census utilization surveys [[fed-g17-capnotes]].'])],
                           'pending': ['How seasonal factors are estimated for IP (method details are on the G.17 '
                                       'methodology pages, not summarized here).'],
                           'links': [('Federal Reserve Board: G.17 Industrial Production and Capacity Utilization',
                                      'https://www.federalreserve.gov/releases/g17/current/default.htm'),
                                     ('Federal Reserve Board: G.17 explanatory notes (IP)',
                                      'https://www.federalreserve.gov/releases/g17/IpNotes.htm'),
                                     ('Federal Reserve Board: G.17 explanatory notes (capacity)',
                                      'https://www.federalreserve.gov/releases/g17/CapNotes.htm')],
                           'course': [('macro',
                                       6,
                                       'The Macroeconomic Perspective',
                                       '6.3',
                                       '6-3-tracking-real-gdp-over-time',
                                       'Tracking Real GDP over Time (business cycles)'),
                                      ('macro',
                                       11,
                                       'The Aggregate Demand/Aggregate Supply Model',
                                       '11.2',
                                       '11-2-building-a-model-of-aggregate-demand-and-aggregate-supply',
                                       'Building a Model of Aggregate Demand and Aggregate Supply (potential '
                                       'GDP)')]},
 'exchange-rates': {'fred': ['DEXUSEU', 'DEXJPUS', 'DEXCHUS', 'DEXMXUS', 'EXUSEU'],
                    'numbers': [{'label': 'U.S. dollars per euro (daily)',
                                 'series': 'DEXUSEU',
                                 'fmt': 'num4',
                                 'change': 'pct'},
                                {'label': 'Japanese yen per U.S. dollar (daily)',
                                 'series': 'DEXJPUS',
                                 'fmt': 'num2',
                                 'change': 'pct'},
                                {'label': 'Chinese yuan per U.S. dollar (daily)',
                                 'series': 'DEXCHUS',
                                 'fmt': 'num4',
                                 'change': 'pct'},
                                {'label': 'Mexican pesos per U.S. dollar (daily)',
                                 'series': 'DEXMXUS',
                                 'fmt': 'num4',
                                 'change': 'pct'}],
                    'chart': {'title': 'U.S. dollars per euro',
                              'fmt': 'num4',
                              'zero': False,
                              'note': 'Monthly average. A rising line means the euro buys more dollars (the dollar '
                                      'weakened against the euro). Use Compare to chart the yen, yuan and peso.',
                              'source': 'Federal Reserve H.10 via FRED',
                              'series': [{'id': 'EXUSEU', 'label': 'Dollars per euro'}]},
                    'what': {'definition': 'The Federal Reserve’s H.10 release reports daily rates of exchange of '
                                           'major currencies against the U.S. dollar [[fed-h10-about]]: how many '
                                           'units of a foreign currency one dollar buys, or, for some currencies, '
                                           'how many dollars one unit buys [[fed-h10]].',
                             'formula': 'Most H.10 rates are quoted in foreign currency units per U.S. dollar; '
                                        'rates marked with an asterisk, such as the euro, are U.S. dollars per '
                                        'currency unit [[fed-h10]].',
                             'why': 'Exchange rates set the price of imports, exports and foreign travel, and link '
                                    'U.S. interest rates and prices to the rest of the world.'},
                    'glance': [('Who produces it',
                                'The Federal Reserve Board (H.10, weekly; G.5 monthly averages) [[fed-h10-about]]'),
                               ('What the rates are',
                                'Noon buying rates in New York for cable transfers, certified by the New York Fed '
                                '[[fed-h10-about]]'),
                               ('How often',
                                'Daily rates, published weekly; country data updated Mondays at 4:15 p.m. '
                                '[[fed-h10-about]]')],
                    'measured': [('Where the numbers come from',
                                  ['The H.10 rates are noon buying rates in New York for cable transfers payable '
                                   'in the listed currencies [[fed-h10-about]]. They are certified by the Federal '
                                   'Reserve Bank of New York for customs purposes, as required by section 522 of '
                                   'the amended Tariff Act of 1930 [[fed-h10-about]].']),
                                 ('Reading the quotes',
                                  ['Rates are in currency units per U.S. dollar except where marked with an '
                                   'asterisk, which are U.S. dollars per currency unit [[fed-h10]]; the euro, the '
                                   'British pound and the Australian dollar are among the asterisked rates '
                                   '[[fed-h10]]. So a rise in the yen or peso rate means a stronger dollar, but a '
                                   'rise in the euro rate means a weaker dollar.']),
                                 ('Timing and revisions',
                                  ['The weekly H.10 contains daily bilateral rates from the previous week; country '
                                   'data are updated weekly on Mondays at 4:15 p.m. [[fed-h10-about]]. Past '
                                   'releases are not revised and may not reflect later revisions to the data '
                                   '[[fed-h10-about]]. Monthly averages are published on the G.5 and annual '
                                   'averages on the G.5A [[fed-h10-about]].'])],
                    'pending': ['How the New York Fed collects the noon buying rates (sources and time window).',
                                'How the Chinese renminbi rate is set or managed (not described on the saved Fed '
                                'pages).'],
                    'links': [('Federal Reserve Board: H.10 Foreign Exchange Rates',
                               'https://www.federalreserve.gov/releases/h10/current/default.htm'),
                              ('Federal Reserve Board: H.10 About',
                               'https://www.federalreserve.gov/releases/h10/about.htm'),
                              ('Federal Reserve Board: G.5 monthly averages',
                               'https://www.federalreserve.gov/releases/g5/current/default.htm')],
                    'course': [('macro',
                                16,
                                'Exchange Rates and International Capital Flows',
                                '16.1',
                                '16-1-how-the-foreign-exchange-market-works',
                                'How the Foreign Exchange Market Works'),
                               ('macro',
                                16,
                                'Exchange Rates and International Capital Flows',
                                '16.2',
                                '16-2-demand-and-supply-shifts-in-foreign-exchange-markets',
                                'Demand and Supply Shifts in Foreign Exchange Markets'),
                               ('macro',
                                16,
                                'Exchange Rates and International Capital Flows',
                                '16.3',
                                '16-3-macroeconomic-effects-of-exchange-rates',
                                'Macroeconomic Effects of Exchange Rates')]},
 'dollar-index': {'fred': ['DTWEXBGS', 'RTWEXBGS', 'TWEXBGSMTH'],
                  'numbers': [{'label': 'Nominal broad dollar index (daily)',
                               'series': 'DTWEXBGS',
                               'fmt': 'index1',
                               'change': 'pct'},
                              {'label': 'Real broad dollar index (monthly)',
                               'series': 'RTWEXBGS',
                               'fmt': 'index1',
                               'change': 'pct'}],
                  'chart': {'title': 'Broad dollar index',
                            'fmt': 'index1',
                            'zero': False,
                            'note': 'Monthly, January 2006 = 100. Higher means a stronger dollar.',
                            'source': 'Federal Reserve H.10 via FRED',
                            'series': [{'id': 'TWEXBGSMTH', 'label': 'Nominal'},
                                       {'id': 'RTWEXBGS', 'label': 'Real (inflation-adjusted)'}]},
                  'what': {'definition': 'The broad dollar index is a weighted average of the foreign exchange '
                                         'value of the U.S. dollar against the currencies of a broad group of '
                                         'major U.S. trading partners [[fed-h10]]. The <strong>real</strong> index '
                                         'adjusts for consumer price inflation in each country '
                                         '[[fed-h10-summary]].',
                           'formula': 'Each day the index changes by a geometrically weighted average of the '
                                      'changes in the dollar’s bilateral exchange rates [[fed-dollar-2019]]; each '
                                      'currency’s weight is that economy’s share of total U.S. trade in goods and '
                                      'services [[fed-dollar-2019]]. Index: January 2006 = 100 [[fed-h10-qa]].',
                           'why': 'A single number for “the dollar” shows whether U.S. goods are getting cheaper '
                                  'or dearer for the rest of the world as a whole, not just against one currency.'},
                  'glance': [('Who produces it',
                              'Staff of the Federal Reserve Board (H.10 nominal/real indexes) [[fed-h10-weights]]'),
                             ('Currencies',
                              '26, covering about 90 percent of U.S. bilateral trade when the method was revised '
                              'in 2019 [[fed-dollar-2019]]'),
                             ('How often', 'Nominal: daily and monthly; real: monthly only [[fed-h10-about]]'),
                             ('Weights',
                              'Updated annually [[fed-h10-summary]]; largest 2026 weights: euro area, Mexico, '
                              'Canada, China [[fed-h10-weights]]')],
                  'measured': [('What goes into it',
                                ['The indexes are designed to help estimate the overall effects of dollar exchange '
                                 'rate movements on U.S. international trade [[fed-dollar-2019]]. The broad index '
                                 'includes economies whose bilateral trade with the United States is at least 0.5 '
                                 'percent of the U.S. total; when it was revised in 2019 it had 26 currencies, '
                                 'split into an advanced foreign economies (AFE) index of seven and an emerging '
                                 'market economies (EME) index of 19 [[fed-dollar-2019]].',
                                 'Weights are based on total bilateral trade—goods and services imports plus '
                                 'exports—excluding trade in oil, gold, and military equipment '
                                 '[[fed-dollar-2019]]. In the weights as of February 2, 2026, the euro area has '
                                 '21.0 percent, Mexico 14.8, Canada 12.8 and China 10.9 [[fed-h10-weights]].']),
                               ('The 2019 revision',
                                ['Effective February 4, 2019, the Board changed the method so weights reflect '
                                 'trade in both goods and services, and renamed the Major index the AFE index and '
                                 'the OITP index the EME index [[fed-h10-qa]]. The new indexes are indexed to '
                                 'January 2006, with an estimated history back to March 1973 [[fed-h10-qa]]. From '
                                 'June 24, 2019, the daily indexes were re-indexed so that the January 2006 '
                                 'monthly average equals 100 [[fed-h10-qa]].']),
                               ('Nominal and real',
                                ['Nominal indexes are available daily and monthly; real indexes only monthly '
                                 '[[fed-h10-about]]. The real indexes are adjusted using consumer price indexes '
                                 '[[fed-h10-summary]].']),
                               ('Revisions',
                                ['The currency weights are updated and revised annually, and changes to the '
                                 'weights will likely change past values of both the nominal and real indexes '
                                 '[[fed-h10-summary]].'])],
                  'pending': ['Exact formula for the real index (which price indexes, and how they enter).',
                              'Current membership counts (AFE/EME) confirmed in words on a current Fed page; the '
                              '2019 note gives 26, 7 and 19, and the current weights table lists 26 economies, but '
                              'no current page states the counts.',
                              'The H.10 summary page says weights were “last revised on March 24, 2025,” while the '
                              'weights page shows weights “as of February 2, 2026”; confirm which is current '
                              'before stating a revision date.'],
                  'links': [('Federal Reserve Board: Nominal/Real dollar indexes',
                             'https://www.federalreserve.gov/releases/h10/summary/default.htm'),
                            ('Federal Reserve Board: Currency weights',
                             'https://www.federalreserve.gov/releases/h10/weights/default.htm'),
                            ('Federal Reserve Board: Revisions to the Federal Reserve Dollar Indexes (2019)',
                             'https://www.federalreserve.gov/econres/notes/ifdp-notes/revisions-to-the-federal-reserve-dollar-indexes-20190115.htm')],
                  'course': [('macro',
                              16,
                              'Exchange Rates and International Capital Flows',
                              '16.3',
                              '16-3-macroeconomic-effects-of-exchange-rates',
                              'Macroeconomic Effects of Exchange Rates'),
                             ('macro',
                              16,
                              'Exchange Rates and International Capital Flows',
                              '16.1',
                              '16-1-how-the-foreign-exchange-market-works',
                              'How the Foreign Exchange Market Works (appreciation and depreciation)')]},
 'retail-sales': {'fred': ['RSAFS', 'RRSFS'],
                  'numbers': [{'label': 'Retail and food services sales (monthly, seasonally adjusted)',
                               'series': 'RSAFS',
                               'fmt': 'usd_mil',
                               'change': 'pct'},
                              {'label': 'Growth from a year earlier',
                               'series': 'RSAFS',
                               'fmt': 'pct1',
                               'change': 'pp',
                               'transform': 'yoy'},
                              {'label': 'Real retail and food services sales (1982–84 dollars)',
                               'series': 'RRSFS',
                               'fmt': 'usd_mil',
                               'change': 'pct'}],
                  'chart': {'title': 'Retail sales growth (12-month change)',
                            'fmt': 'pct1',
                            'zero': True,
                            'note': '',
                            'source': 'Census Bureau via FRED',
                            'series': [{'id': 'RSAFS',
                                        'label': 'Retail and food services sales',
                                        'transform': 'yoy'}]},
                  'what': {'definition': 'Advance retail sales are the Census Bureau’s early national estimate of '
                                         'total sales at retail and food service establishments in the United '
                                         'States, and of the change from the month before [[census-marts-meth]]. A '
                                         'retail establishment is one that sells merchandise to the general public '
                                         '(final consumers) [[census-marts-meth]]. Sales are net of refunds for '
                                         'returned merchandise and exclude sales taxes collected from customers '
                                         '[[census-retail-defs]]. They are in current dollars—adjusted for '
                                         'seasonal variation and holiday and trading-day differences, but not for '
                                         'price changes [[census-marts-nov26]].',
                           'formula': 'For each detailed industry: advance estimate = (this month’s ÷ last month’s '
                                      'weighted sales, using only firms that reported both months) × last month’s '
                                      'preliminary estimate from the larger Monthly Retail Trade Survey '
                                      '[[census-marts-meth]]. Industry estimates are then added up '
                                      '[[census-marts-meth]].',
                           'why': 'It’s the earliest monthly look at how much people are spending in stores and '
                                  'restaurants.'},
                  'glance': [('Who produces it',
                              'U.S. Census Bureau, in the Advance Monthly Retail Trade Survey (MARTS) '
                              '[[census-marts-meth]], a designated principal economic indicator '
                              '[[census-marts-about]]'),
                             ('Data source',
                              'Business survey: about 4,800 firms drawn from the roughly 13,000-unit Monthly '
                              'Retail Trade Survey sample [[census-marts-meth]]'),
                             ('How often',
                              'Monthly, approximately ten business days after the month ends '
                              '[[census-marts-meth]], at 8:30 a.m. Eastern [[census-marts-nov26]] '
                              '[[census-econ-cal]]'),
                             ('Revisions',
                              'Revised one month later by the larger Monthly Retail Trade Survey '
                              '[[census-marts-meth]]')],
                  'measured': [('Who produces it',
                                ['The Census Bureau conducts the Advance Monthly Sales for Retail and Food '
                                 'Services Survey (MARTS) to produce early national estimates of total sales and '
                                 'month-to-month change for retail and food service establishments '
                                 '[[census-marts-meth]]. It covers retail trade (NAICS sectors 44–45) and food '
                                 'services and drinking places (NAICS 722) [[census-marts-about]].',
                                 'MARTS is one of four linked programs—with the Monthly Retail Trade Survey '
                                 '(MRTS), the Annual Retail Trade Survey and the Quarterly E-Commerce Report—that '
                                 'together produce the Census Bureau’s retail data [[census-retail-about]].']),
                               ('Who is sampled, and how many',
                                ['MARTS is a sample of approximately 4,800 units (companies and EINs) selected '
                                 'from the MRTS sample of about 13,000 units [[census-marts-meth]]. Units are '
                                 'grouped by industry and by size of monthly sales and selected with probability '
                                 'proportional to size [[census-marts-meth]]; some 1,150 firms with a large effect '
                                 'on their industry’s sales are selected with certainty [[census-marts-about]]. '
                                 'The sample is weighted and benchmarked to represent the complete universe of '
                                 'over three million retail and food services firms [[census-marts-nov26]].',
                                 'No new businesses (“births”) are added; instead the MARTS sample is redesigned '
                                 'and reselected about every 2½ to 3 years [[census-marts-meth]]. Since the April '
                                 '2025 annual revision, firms without paid employees (nonemployers) are no longer '
                                 'included in the estimates [[census-marts-meth]].']),
                               ('How the data are collected',
                                ['Data are collected by internet or telephone [[census-marts-meth]], for activity '
                                 'during the calendar month [[census-marts-meth]]. Telephone follow-up begins on '
                                 'the third business day after the month ends, and collection is finished by the '
                                 'sixth business day [[census-marts-meth]]. Response is voluntary '
                                 '[[census-marts-meth]].']),
                               ('Estimation, timing and revisions',
                                ['Most nonrespondents are not imputed, so MARTS uses a “link-relative” estimator: '
                                 'for each detailed industry, the ratio of this month’s to last month’s weighted '
                                 'sales among firms that reported both months is multiplied by last month’s '
                                 'preliminary estimate from the larger MRTS [[census-marts-meth]]. Broader totals '
                                 'are sums of the detailed industries [[census-marts-meth]].',
                                 'Advance estimates come out approximately ten business days after the reference '
                                 'month [[census-marts-meth]], at 8:30 a.m. Eastern [[census-marts-nov26]], and '
                                 'are revised one month later by MRTS estimates [[census-marts-meth]]. Once a year '
                                 'the monthly estimates are reconciled with and benchmarked to the annual survey '
                                 '[[census-retail-about]], now the Annual Integrated Economic Survey (AIES) '
                                 '[[census-marts-nov26]].']),
                               ('Seasonal adjustment and dollars',
                                ['Estimates are adjusted for seasonal variation and holiday and trading-day '
                                 'differences with the Census Bureau’s X-13ARIMA-SEATS program '
                                 '[[census-marts-meth]], but not for price changes [[census-marts-nov26]]. All '
                                 'dollar values are current dollars, so when comparing with earlier years users '
                                 'should also consider price changes [[census-retail-defs]].']),
                               ('What it’s used for',
                                ['Retail sales are one of the primary measures of consumer demand for both durable '
                                 'and non-durable goods, and they are used as inputs for estimating personal '
                                 'consumption expenditures [[census-marts-meth]]. BEA uses the estimates as an '
                                 'input for estimating GDP [[census-marts-about]].']),
                               ('Known limitations',
                                ['<strong>Sampling error:</strong> the ranges shown with each change are 90 '
                                 'percent confidence intervals; if the interval contains zero, the change is not '
                                 'statistically significant [[census-marts-meth]].',
                                 '<strong>Nonsampling error</strong>—from nonresponse, incomplete coverage, or '
                                 'recording and coding mistakes—is not measured directly [[census-marts-meth]].',
                                 '<strong>Scope:</strong> the figures count sales by stores primarily engaged in '
                                 'retail trade, so they leave out retail sales by manufacturers, wholesalers and '
                                 'service establishments [[census-retail-defs]].'])],
                  'pending': ['Average size of revisions to the advance estimate. The MARTS “About” page says '
                              '“two-tenths of one percent,” but that page also has outdated details '
                              '(mail-out/mail-back collection, release “about 9 working days” after the month), so '
                              'the figure needs a current source.',
                              'MARTS response rate (not found on the pages read).',
                              'Which series are seasonally adjusted directly and which by aggregation.'],
                  'links': [('Census Bureau: Advance Monthly Retail Sales (latest release)',
                             'https://www.census.gov/retail/sales.html'),
                            ('Census Bureau: MARTS methodology',
                             'https://www.census.gov/retail/marts/how_surveys_are_collected.html'),
                            ('Census Bureau: economic indicator calendar',
                             'https://www.census.gov/economic-indicators/calendar-listview.html')],
                  'course': [('macro',
                              6,
                              'The Macroeconomic Perspective',
                              '6.1',
                              '6-1-measuring-the-size-of-the-economy-gross-domestic-product',
                              'Measuring the Size of the Economy: GDP (mentions the Census Bureau’s monthly retail '
                              'survey)')]},
 'housing-starts': {'fred': ['HOUST', 'PERMIT'],
                    'numbers': [{'label': 'Housing starts (annual rate)',
                                 'series': 'HOUST',
                                 'fmt': 'thous',
                                 'change': 'pct'},
                                {'label': 'Building permits (annual rate)',
                                 'series': 'PERMIT',
                                 'fmt': 'thous',
                                 'change': 'pct'}],
                    'chart': {'title': 'Housing starts and building permits',
                              'fmt': 'thous',
                              'zero': True,
                              'note': 'Seasonally adjusted annual rates.',
                              'source': 'Census Bureau and HUD via FRED',
                              'series': [{'id': 'HOUST', 'label': 'Housing starts'},
                                         {'id': 'PERMIT', 'label': 'Building permits'}]},
                    'what': {'definition': 'Housing starts count new, privately owned housing units whose '
                                           'construction began during the month; “HUD-code” manufactured (mobile) '
                                           'homes are excluded [[census-nrc]]. Construction starts when excavation '
                                           'begins for the footings or foundation, and all units in a multifamily '
                                           'building count as started at that moment [[census-soc-defs]]. A '
                                           'housing unit is a house, an apartment, a group of rooms, or a single '
                                           'room intended as separate living quarters, so each apartment counts as '
                                           'one unit [[census-soc-defs]].',
                             'formula': 'Seasonally adjusted annual rate (SAAR) = seasonally adjusted monthly '
                                        'value × 12. It is not a forecast; it describes the pace in that month '
                                        '[[census-soc-meth]].',
                             'why': 'Builders break ground only when they expect buyers or renters, so starts show '
                                    'how they read the economy.'},
                    'glance': [('Who produces it',
                                'Census Bureau and the Department of Housing and Urban Development (HUD), '
                                'announced jointly [[census-nrc-nov26]]; HUD partially funds the survey '
                                '[[census-soc-meth]]'),
                               ('Data source',
                                'Survey of Construction: field representatives sample building permits and follow '
                                'them to the start of construction [[census-soc-meth]], tied to totals from the '
                                'Building Permits Survey [[census-nrc]]'),
                               ('How often',
                                'Monthly, in the New Residential Construction release at 8:30 a.m. Eastern '
                                '[[census-nrc-nov26]] [[census-econ-cal]]'),
                               ('Shown as',
                                'A seasonally adjusted annual rate (monthly value × 12) [[census-soc-meth]]')],
                    'measured': [('Who produces it',
                                  ['New Residential Construction data come from the Building Permits Survey and '
                                   'the Survey of Construction (SOC), which is partially funded by HUD '
                                   '[[census-nrc]]. The monthly release is announced jointly by the Census Bureau '
                                   'and HUD [[census-nrc-nov26]]. Response to the SOC is voluntary '
                                   '[[census-soc-meth]].']),
                                 ('How the sample works',
                                  ['Census field representatives visit a sample of permit offices, select a sample '
                                   'of permits issued for new housing, and follow them to see when construction '
                                   'starts and is completed [[census-soc-meth]]. The monthly sample covers '
                                   'approximately 900 permit-issuing places [[census-soc-meth]]. Permits for '
                                   'buildings with 1 to 4 units are sampled at an overall rate of 1 in 50 units, '
                                   'and all permits for buildings with five units or more are included '
                                   '[[census-soc-meth]].',
                                   'Builders or owners who took out the sampled permits are interviewed for start '
                                   'and completion dates [[census-nrc-rel]]. If they can’t be reached, field '
                                   'representatives may get key dates by a site visit or from the permit office '
                                   '[[census-soc-meth]]. Each month key dates are collected for approximately 94% '
                                   'of buildings requiring an interview [[census-soc-meth]].',
                                   'In areas that don’t require permits, field representatives drive the roads of '
                                   'sampled land areas at least once every 3 months looking for new construction '
                                   '[[census-soc-meth]]. These non-permit areas account for less than 1 percent of '
                                   'the estimates, and their estimates are being discontinued starting with '
                                   'January 2027 data [[census-nrc-nov26]].']),
                                 ('From sample to national estimate',
                                  ['Starts in the SOC sample are ratio-adjusted to the more complete count of '
                                   'permits from the Building Permits Survey [[census-soc-meth]], then adjusted '
                                   'for units started before a permit was issued and for late reports '
                                   '[[census-soc-meth]]. Final estimates of starts are adjusted about 4 percent '
                                   'for pre-permit starts and late reports [[census-soc-meth]].',
                                   'SOC estimates are published only for the United States and the four Census '
                                   'regions; the sample is too small for state or local estimates '
                                   '[[census-soc-meth]]. Building permits are the only new-construction series '
                                   'available for smaller areas [[census-soc-meth]].']),
                                 ('Why permits and starts differ',
                                  ['Permits don’t turn one-for-one into starts: some projects are abandoned or '
                                   'redesigned after the permit is issued, and permit offices often classify '
                                   'townhouses as multifamily while the Census Bureau counts them as single-family '
                                   '[[census-nrc-rel]]. In 2025 housing starts were 5.3% less than building '
                                   'permits [[census-nrc-rel]].']),
                                 ('Timing, seasonal adjustment and revisions',
                                  ['Each monthly release revises the two previous months [[census-soc-meth]], and '
                                   'with April data each year the seasonally adjusted annual rates for the '
                                   'previous 63 months are revised [[census-soc-meth]]. On average, preliminary '
                                   'seasonally adjusted estimates of total permits, starts and completions are '
                                   'revised 3.8 percent or less [[census-nrc-nov26]].',
                                   'Seasonal factors are developed with X-13ARIMA-SEATS, using the X-11 '
                                   'filter-based procedure [[census-soc-meth]]. Seasonal factors estimate average '
                                   'weather effects for each month; they do not account for abnormal weather '
                                   '[[census-soc-meth]].']),
                                 ('Known limitations',
                                  ['<strong>Noisy month to month:</strong> the Census Bureau notes it may take six '
                                   'months to establish an underlying trend for total starts [[census-nrc-nov26]]. '
                                   'Ranges in the release are 90 percent confidence intervals that cover only '
                                   'sampling variability [[census-nrc-nov26]].',
                                   '<strong>Changing now:</strong> with the January 2027 release on February 18, '
                                   '2027, the SOC completes a scheduled sample redesign [[census-nrc]], the first '
                                   'since the January 2005 estimates [[census-soc-redesign]]. The Census Bureau '
                                   'says the redesign will not create a break in the published time series '
                                   '[[census-soc-redesign]].'])],
                    'pending': ['Building Permits Survey coverage: the BPS methodology page says slightly less '
                                'than half of permit-issuing places are surveyed monthly, while the 2027 redesign '
                                'FAQ says BPS has collected from the full universe since January 2022. Resolve '
                                'before stating how permits are collected.',
                                'Share of construction in non-permit areas: older Census pages say “less than 2 '
                                'percent” (SOC methodology, release FAQ) and “about 2.5 percent” (permits/starts '
                                'relationships paper); the current release says less than 1 percent. Only the '
                                'current figure is used above.',
                                'SOC unit response rate (only the key-date collection rate of about 94% was '
                                'found).'],
                    'links': [('Census Bureau: New Residential Construction (latest release)',
                               'https://www.census.gov/construction/nrc/index.html'),
                              ('Census Bureau: Survey of Construction methodology',
                               'https://www.census.gov/construction/soc/methodology.html'),
                              ('Census Bureau: economic indicator calendar',
                               'https://www.census.gov/economic-indicators/calendar-listview.html')],
                    'course': [('macro',
                                6,
                                'The Macroeconomic Perspective',
                                '6.1',
                                '6-1-measuring-the-size-of-the-economy-gross-domestic-product',
                                'Measuring the Size of the Economy: GDP (investment includes residential housing '
                                'construction)')]},
 'home-prices': {'fred': ['MSPUS', 'CSUSHPINSA', 'USSTHPI'],
                 'numbers': [{'label': 'Median sales price of houses sold (quarterly)',
                              'series': 'MSPUS',
                              'fmt': 'usd0',
                              'change': 'pct'},
                             {'label': 'S&P Cotality Case-Shiller U.S. National Index, change from a year earlier',
                              'series': 'CSUSHPINSA',
                              'fmt': 'pct1',
                              'change': 'pp',
                              'transform': 'yoy'},
                             {'label': 'FHFA House Price Index (all transactions), change from a year earlier',
                              'series': 'USSTHPI',
                              'fmt': 'pct1',
                              'change': 'pp',
                              'transform': 'yoy'}],
                 'chart': {'title': 'Home price growth (change from a year earlier)',
                           'fmt': 'pct1',
                           'zero': True,
                           'note': '',
                           'source': 'S&P Dow Jones Indices and FHFA via FRED',
                           'series': [{'id': 'CSUSHPINSA',
                                       'label': 'Case-Shiller national index',
                                       'transform': 'yoy'},
                                      {'id': 'USSTHPI',
                                       'label': 'FHFA all-transactions index',
                                       'transform': 'yoy'}]},
                 'what': {'definition': 'The Census Bureau’s median sales price of new houses sold is the middle '
                                        'of all reported sales prices: half of the new single-family houses sold '
                                        'went for less and half for more [[census-soc-defs]]. The sales price is '
                                        'the price agreed when the first sales contract is signed or deposit made, '
                                        'and it includes the improved lot [[census-soc-defs]]. It covers only '
                                        'newly built houses that were built for sale [[census-nrc-vs-nrs]].',
                          'formula': 'Median = the middle point of all reported sales prices, chosen so that half '
                                     'the houses sold below it and half above [[census-soc-defs]].',
                          'why': 'It shows what it costs to buy a newly built home.'},
                 'glance': [('Who produces it',
                             'Census Bureau and HUD, in New Residential Sales [[census-nrs-oct26]], using the '
                             'Survey of Construction [[census-nrs]]'),
                            ('What it covers',
                             'New single-family houses built for sale only [[census-nrc-vs-nrs]]; existing-home '
                             'sales come from the National Association of Realtors [[census-nrs-existing]]'),
                            ('How often',
                             'Monthly, at 10:00 a.m. Eastern [[census-nrs-oct26]] [[census-econ-cal]]; quarterly '
                             'sales by price come with the last month of each quarter [[census-soc-meth]]'),
                            ('Read with care',
                             'Changes reflect shifts in the mix of houses sold, as well as price changes '
                             '[[census-nrs-oct26]]'),
                            ('FHFA House Price Index',
                             'Federal Housing Finance Agency: a weighted, repeat-sales index of single-family '
                             'house prices [[fhfa-hpi]]'),
                            ('Data source',
                             'Repeat mortgage transactions on single-family properties whose mortgages Fannie Mae '
                             'or Freddie Mac purchased or securitized, since January 1975 [[fhfa-hpi]]'),
                            ('How often',
                             'Monthly, at 9:00 a.m. ET; a fuller report every three months [[fhfa-hpi-faq]]'),
                            ('Series on this page',
                             'USSTHPI, the quarterly All-Transactions index, which adds appraisal values from '
                             'refinance mortgages to purchase prices [[fhfa-hpi-faq]]')],
                 'measured': [('Who produces it',
                               ['New Residential Sales provides national data on median and average prices of new '
                                'single-family houses, from the Survey of Construction, which is partially funded '
                                'by HUD [[census-nrs]]. The monthly release is announced jointly by the Census '
                                'Bureau and HUD [[census-nrs-oct26]].']),
                              ('What counts as a sale and a price',
                               ['Only houses <em>built for sale</em>—where the builder sells the house and lot '
                                'together—are in the sales series; contractor-built, owner-built and '
                                'built-for-rent houses are not [[census-nrc-vs-nrs]]. A house counts as sold when '
                                'a sales contract is signed or a deposit is accepted [[census-soc-defs]], at any '
                                'stage of construction [[census-nrs-existing]].',
                                'The sales price generally does not reflect later change orders, and it leaves out '
                                'extras or options the buyer paid for in cash [[census-soc-defs]].']),
                              ('How the data are collected',
                               ['Census field representatives follow sampled building permits to see when '
                                'single-family houses built to be sold are sold, and they also collect physical '
                                'and financial characteristics [[census-nrc-faq]]. Because a sale can happen '
                                'before a permit is issued, preliminary sales figures include an estimate of these '
                                'prior sales [[census-nrs-oct26]].']),
                              ('Timing and revisions',
                               ['New Residential Sales comes out monthly at 10:00 a.m. Eastern '
                                '[[census-nrs-oct26]] [[census-econ-cal]]. Each release revises the three previous '
                                'months [[census-soc-meth]]. Quarterly estimates of sales by price and financing '
                                'are released with the data for the last month of each quarter '
                                '[[census-soc-meth]].']),
                              ('Known limitations',
                               ['<strong>A median is not a price index.</strong> Changes in sales price data '
                                'reflect changes in the distribution of houses by region, size and so on, as well '
                                'as changes in the prices of houses with identical characteristics '
                                '[[census-nrs-oct26]]. The Census Bureau also publishes a price index for new '
                                'single-family houses sold, which includes the value of the land and is available '
                                'quarterly at the national level [[census-cpi-const]].',
                                '<strong>Missing prices:</strong> in 2025 the weighted item response rate for '
                                'single-family sales price was 65 percent [[census-soc-meth]]. Ranges shown in the '
                                'release are 90-percent confidence intervals that account only for sampling '
                                'variability [[census-nrs-oct26]].',
                                '<strong>New vs. existing homes:</strong> existing-home sales (from the National '
                                'Association of Realtors) are mostly counted at closing, so new home sales usually '
                                'lead existing home sales by a month or two [[census-nrs-existing]].']),
                              ('Other home-price measures',
                               ['Other widely followed measures include the Case-Shiller home price indexes and '
                                'the FHFA House Price Index. <em>(Their methods will be added from their '
                                'producers’ own documentation.)</em>']),
                              ('FHFA House Price Index: what it measures',
                               ['The FHFA House Price Index (HPI) is a broad measure of single-family house prices '
                                '[[fhfa-hpi]]. It is a weighted, <strong>repeat-sales</strong> index: it measures '
                                'average price changes in repeat sales or refinancings of the same properties '
                                '[[fhfa-hpi]]. Comparing the same properties over time helps control for '
                                'differences in the quality and mix of homes, which is why FHFA calls it a '
                                '“constant-quality” index [[fhfa-hpi-faq]].',
                                'So it is neither a mean nor a median price: it is meant to capture the change in '
                                'the price of housing rather than the change in the average or median sale price '
                                '[[fhfa-hpi-faq]]. That is the key difference from the Census median sales price '
                                'above. The index is not adjusted for inflation [[fhfa-hpi-faq]].']),
                              ('Which transactions are used',
                               ['FHFA builds the index from more than 100 million home sale and refinance '
                                'transactions involving mortgages purchased or securitized by Fannie Mae and '
                                'Freddie Mac [[fhfa-hpi-faq]]. The flagship Purchase-Only index uses single-family '
                                'properties with conforming, conventional mortgages; it excludes condominiums, '
                                'cooperatives, multi-unit properties and planned unit developments, and filters '
                                'out likely recording errors [[fhfa-hpi-faq]]. Distressed sales, such as short '
                                'sales and sales of bank-owned properties, are included in all but the '
                                'Distress-Free index [[fhfa-hpi-faq]].',
                                'Because the data come from Fannie Mae and Freddie Mac, they cover a broad share '
                                'of the market but not all residential mortgage transactions [[fhfa-hpi-faq]].']),
                              ('Purchase-Only and All-Transactions',
                               ['FHFA’s flagship index is the <strong>Purchase-Only</strong> index, built from '
                                'purchase transactions and seasonally adjusted [[fhfa-hpi-faq]]. The '
                                '<strong>All-Transactions</strong> index—the one charted here—adds appraisal '
                                'values from refinance mortgages to the purchase data [[fhfa-hpi-faq]]. An '
                                'Expanded-Data index also adds FHA-backed mortgages and county recorder sales '
                                'records, including cash sales [[fhfa-hpi-faq]].']),
                              ('How it is calculated',
                               ['FHFA uses a modified version of the Case-Shiller methodology, a geometric '
                                'weighted repeat-sales procedure [[fhfa-hpi-faq]]; its technical description '
                                '(1996) calls this a modified version of the weighted-repeat sales methodology '
                                'proposed by Case and Shiller (1989) [[fhfa-hpi-tech]]. For the quarterly index, '
                                'transactions are grouped by quarter, and the loan origination date is the '
                                'transaction date [[fhfa-hpi-faq]]. Seasonally adjusted versions use the Census '
                                'Bureau’s X-13 ARIMA procedure [[fhfa-hpi-faq]].',
                                'Most FHFA indexes are set to 100 in the first quarter of 1991, but '
                                'All-Transactions indexes keep their original base periods: for states and census '
                                'divisions, 100 in the first quarter of 1980 [[fhfa-hpi-faq]].']),
                              ('Timing and revisions',
                               ['FHFA generally receives data on new mortgages about two months after origination '
                                '[[fhfa-hpi-faq]]. Past values are revised as new repeat transactions, older '
                                '(“seasoned”) loans and late-arriving data come in [[fhfa-hpi-faq]]. Quarterly '
                                'indexes come out every three months; the next is due Tuesday, February 23, 2027, '
                                'covering the fourth quarter of 2026 [[fhfa-hpi]].'])],
                 'pending': ['Methodology of the Case-Shiller indexes and the FHFA House Price Index (from their '
                             'producers’ documentation).',
                             'How the Census Bureau computes medians (it points to '
                             'www.census.gov/construction/nrs/pdf/med_sumt.pdf; saved but not yet reviewed) and '
                             'whether the quarterly MSPUS median is computed directly from quarterly sales.',
                             'Methodology of the Census constant-quality (Laspeyres) price index for new houses '
                             'sold.',
                             'S&P Cotality Case-Shiller index methodology (the S&P site is not reachable from this '
                             'project).',
                             'Base period of the national All-Transactions index (FRED labels USSTHPI “Index '
                             '1980:Q1=100”; FHFA’s FAQ states 1980:Q1 only for states and divisions).',
                             'Whether the national All-Transactions index is published seasonally adjusted (FRED’s '
                             'USSTHPI is not seasonally adjusted).'],
                 'links': [('Census Bureau: New Residential Sales (latest release)',
                            'https://www.census.gov/construction/nrs/index.html'),
                           ('Census Bureau: Construction Price Indexes',
                            'https://www.census.gov/construction/cpi/index.html'),
                           ('Census Bureau: Survey of Construction definitions',
                            'https://www.census.gov/construction/soc/definitions.html'),
                           ('FHFA: House Price Index', 'https://www.fhfa.gov/data/hpi'),
                           ('FHFA: House Price Index FAQs', 'https://www.fhfa.gov/faqs/hpi'),
                           ('FHFA: HPI Technical Description',
                            'https://www.fhfa.gov/research/papers/house-price-indexes-hpi-technical-description')],
                 'course': [('macro',
                             9,
                             'Inflation',
                             '9.2',
                             '9-2-how-to-measure-changes-in-the-cost-of-living',
                             'How to Measure Changes in the Cost of Living (why quality and mix changes matter for '
                             'price measures)')]},
 'median-income': {'fred': ['MEHOINUSA672N'],
                   'numbers': [{'label': 'Real median household income (2024 dollars)',
                                'series': 'MEHOINUSA672N',
                                'fmt': 'usd0',
                                'change': 'pct'}],
                   'chart': {'title': 'Real median household income',
                             'fmt': 'usd0',
                             'zero': False,
                             'note': '',
                             'source': 'Census Bureau via FRED',
                             'series': [{'id': 'MEHOINUSA672N', 'label': 'Real median household income'}]},
                   'what': {'definition': 'Median household income is the amount that divides households into two '
                                          'equal groups: half have incomes above the median and half below '
                                          '[[census-income-faq]]. A household is all the people who occupy a '
                                          'housing unit, related or not [[census-income-faq]]. The Census Bureau '
                                          'uses <strong>money income</strong>: income received on a regular basis, '
                                          'excluding capital gains, before taxes and deductions '
                                          '[[census-income-about]]. It does not count noncash benefits such as '
                                          'food stamps, health benefits or subsidized housing '
                                          '[[census-income-about]].',
                            'formula': 'Median = the income that splits households into two equal halves '
                                       '[[census-income-faq]] (unlike the mean, which is total income ÷ number of '
                                       'households [[census-income-faq]]).',
                            'why': 'It tells you how the household in the middle is doing, not just the average.'},
                   'glance': [('Who produces it',
                               'U.S. Census Bureau, in its annual report <em>Income in the United States</em> '
                               '[[census-p60-289]]'),
                              ('Data source',
                               'Current Population Survey Annual Social and Economic Supplement (CPS ASEC), '
                               'conducted in February, March and April [[census-iphi-2026]]'),
                              ('How often',
                               'Annual; the 2025 figures were released September 15, 2026 [[census-iphi-2026]]'),
                              ('Dollars',
                               'Pretax money income [[census-p60-289]], shown in real (inflation-adjusted) dollars '
                               'for history [[census-p60-289]]')],
                   'measured': [('Who produces it',
                                 ['The Census Bureau publishes median household income each year in <em>Income in '
                                  'the United States</em>; the 2025 report is based on the 2026 and earlier CPS '
                                  'ASEC [[census-p60-289]]. The CPS is sponsored jointly by the Census Bureau and '
                                  'BLS [[census-income-faq]], and the CPS ASEC is the official source for annual '
                                  'estimates of income and poverty at the national level [[census-income-faq]].']),
                                ('Where the data come from',
                                 ['The ASEC is a set of supplemental questions added to the monthly CPS, conducted '
                                  'every February, March and April [[census-income-faq]]. It collects data on work '
                                  'experience, income, household composition and receipt of noncash benefits '
                                  '[[census-income-faq]], for the prior calendar year [[census-iphi-2026]].']),
                                ('What counts as income',
                                 ['Money income is counted before payments for income taxes, Social Security, '
                                  'union dues and Medicare deductions [[census-income-about]]. Because it is '
                                  'pretax and leaves out in-kind transfers, the report also shows post-tax income: '
                                  'money income net of federal and state taxes and credits, and payroll taxes '
                                  '(FICA) [[census-p60-289]].']),
                                ('Adjusting for inflation',
                                 ['Historical estimates are expressed in 2025 dollars, using the Chained CPI-U '
                                  '(C-CPI-U) from 2000 to 2025 and the R-CPI-U-RS before 2000 [[census-p60-289]]. '
                                  'Estimates for 2024 in the 2025 report may not match the previous year’s report '
                                  'because of new (Vintage 2025) population controls [[census-p60-289]].']),
                                ('Which survey to use',
                                 ['The CPS ASEC is the Census Bureau’s preferred source for national income '
                                  'analysis [[census-income-source]]; the American Community Survey is recommended '
                                  'for state-level 1-year estimates [[census-income-source]].']),
                                ('Known limitations',
                                 ['<strong>Underreporting:</strong> household survey respondents tend to '
                                  'underreport income; the Census Bureau finds wages and salaries are reported '
                                  'much better than other sources [[census-income-about]].',
                                  '<strong>Falling response:</strong> the weighted response rate for the 2026 CPS '
                                  'ASEC was 61.3%, still below pre-pandemic levels; as response rates decline, the '
                                  'risk of bias increases, and the Census Bureau adjusts the weights for '
                                  'nonresponse [[census-iphi-2026]].',
                                  '<strong>Sampling error:</strong> comparisons in the report are statistically '
                                  'significant at the 90 percent confidence level unless noted '
                                  '[[census-p60-289]].'])],
                   'pending': ['CPS ASEC sample size (the full report and the ASEC technical documentation are on '
                               'www2.census.gov, which could not be reached).',
                               'How the median is computed (FRED’s notes cite linear interpolation from a 2011 '
                               'Census document; not confirmed on a current Census page).',
                               'Exact definition of household income used in the report (whose income is summed; '
                               'Appendix A of the report).'],
                   'links': [('Census Bureau: Income in the United States: 2025',
                              'https://www.census.gov/library/publications/2026/demo/p60-289.html'),
                             ('Census Bureau: About Income',
                              'https://www.census.gov/topics/income-poverty/income/about.html')],
                   'course': [('macro',
                               6,
                               'The Macroeconomic Perspective',
                               '6.2',
                               '6-2-adjusting-nominal-values-to-real-values',
                               'Adjusting Nominal Values to Real Values'),
                              ('micro',
                               15,
                               'Poverty and Economic Inequality',
                               '15.4',
                               '15-4-income-inequality-measurement-and-causes',
                               'Income Inequality: Measurement and Causes')]},
 'poverty-rate': {'fred': ['PPAAUS00000A156NCEN'],
                  'numbers': [{'label': 'Poverty rate, all ages (SAIPE)',
                               'series': 'PPAAUS00000A156NCEN',
                               'fmt': 'pct1',
                               'change': 'pp'}],
                  'chart': {'title': 'Poverty rate',
                            'fmt': 'pct1',
                            'zero': True,
                            'note': '',
                            'source': 'Census Bureau SAIPE via FRED',
                            'series': [{'id': 'PPAAUS00000A156NCEN', 'label': 'Poverty rate, all ages'}]},
                  'what': {'definition': 'The official poverty rate is the share of people in families (or living '
                                         'alone) whose total pretax money income is below their poverty threshold '
                                         '[[census-pov-measures]]. If a family’s total income is less than its '
                                         'threshold, the family and every individual in it are counted as in '
                                         'poverty [[census-pov-measures]].',
                           'formula': 'Ratio of income to poverty = family income ÷ poverty threshold; below 1 '
                                      'means in poverty [[census-pov-measures]]. People whose poverty status can’t '
                                      'be determined are left out of the total (the “poverty universe”) '
                                      '[[census-pov-measures]].',
                           'why': 'It counts how many people fall below a fixed income yardstick for getting by.'},
                  'glance': [('Who produces it',
                              'U.S. Census Bureau, in <em>Poverty in the United States</em> [[census-p60-290]], '
                              'following OMB Statistical Policy Directive 14 [[census-pov-measures]]'),
                             ('Data source',
                              'The CPS Annual Social and Economic Supplement (ASEC), the source of official '
                              'national poverty estimates [[census-pov-about]]'),
                             ('Thresholds',
                              '48 thresholds by family size and ages, the same nationwide, updated yearly with the '
                              'CPI-U [[census-pov-measures]]'),
                             ('How often',
                              'Annual; the 2025 estimates were released September 15, 2026 [[census-iphi-2026]]')],
                  'measured': [('Who produces it',
                                ['The Census Bureau reports the official poverty measure and the Supplemental '
                                 'Poverty Measure (SPM) in its annual report <em>Poverty in the United States</em> '
                                 '[[census-p60-290]]. It follows the Office of Management and Budget’s Statistical '
                                 'Policy Directive 14 [[census-pov-measures]]. The CPS ASEC is the source of '
                                 'official national poverty estimates [[census-pov-about]].']),
                               ('The poverty thresholds',
                                ['Each person or family is assigned one of 48 possible poverty thresholds, which '
                                 'vary by family size and the ages of members [[census-pov-measures]]. The '
                                 'thresholds are the same throughout the United States and are updated annually '
                                 'for inflation using the CPI-U [[census-pov-measures]]. The Census Bureau '
                                 'describes them as “a statistical yardstick, not as a complete description of '
                                 'what people and families need to live” [[census-pov-measures]].',
                                 'The measure was developed in the mid-1960s by Mollie Orshansky of the Social '
                                 'Security Administration; thresholds were derived from the cost of a minimum food '
                                 'diet multiplied by three [[census-pov-about]].']),
                               ('What income counts',
                                ['Poverty status uses money income before taxes, including earnings, unemployment '
                                 'compensation, Social Security, public assistance, interest, dividends and child '
                                 'support [[census-pov-measures]]. It does not include capital gains or losses, '
                                 'noncash benefits such as food stamps and housing subsidies, or tax credits '
                                 '[[census-pov-measures]].',
                                 'The incomes of all related family members living together are added up; people '
                                 'not living with family are compared with their own individual threshold '
                                 '[[census-pov-measures]].']),
                               ('Who is left out',
                                ['Poverty status can’t be determined for people in institutional group quarters '
                                 '(such as prisons or nursing homes), college dormitories, or military barracks, '
                                 'or for unrelated individuals under 15; they are excluded from the poverty '
                                 'universe [[census-pov-measures]].']),
                               ('The Supplemental Poverty Measure',
                                ['The Census Bureau has published the SPM annually since 2011, in collaboration '
                                 'with BLS [[census-iphi-2026]]. The SPM extends the official measure by '
                                 'accounting for government programs for low-income families that the official '
                                 'measure leaves out; it also accounts for geographic differences in housing costs '
                                 'and includes federal and state taxes, work expenses and medical expenses '
                                 '[[census-p60-290]]. The SPM does not replace the official poverty measure '
                                 '[[census-iphi-2026]].']),
                               ('Timing and limitations',
                                ['Annual. The 2025 estimates were released September 15, 2026 '
                                 '[[census-iphi-2026]]. The weighted response rate for the 2026 CPS ASEC was 61.3% '
                                 '[[census-iphi-2026]], and comparisons are tested at the 90% confidence level '
                                 '[[census-iphi-2026]]. For state-to-state comparisons the Census Bureau '
                                 'recommends CPS ASEC 3-year averages [[census-income-source]].'])],
                  'pending': ['A FRED series for the official CPS ASEC poverty rate. PPAAUS00000A156NCEN (the only '
                              'candidate checked) is from SAIPE, a model-based program, not the official CPS ASEC '
                              'rate—see series note.',
                              'Text of OMB Statistical Policy Directive 14.',
                              'CPS ASEC sample size; full report (www2.census.gov PDF could not be reached).'],
                  'links': [('Census Bureau: Poverty in the United States: 2025',
                             'https://www.census.gov/library/publications/2026/demo/p60-290.html'),
                            ('Census Bureau: How the Census Bureau Measures Poverty',
                             'https://www.census.gov/topics/income-poverty/poverty/guidance/poverty-measures.html')],
                  'course': [('micro',
                              15,
                              'Poverty and Economic Inequality',
                              '15.1',
                              '15-1-drawing-the-poverty-line',
                              'Drawing the Poverty Line'),
                             ('micro',
                              15,
                              'Poverty and Economic Inequality',
                              '15.3',
                              '15-3-the-safety-net',
                              'The Safety Net')]},
 'inequality': {'fred': ['GINIALLRF'],
                'numbers': [{'label': 'Gini index of household income',
                             'series': 'GINIALLRF',
                             'fmt': 'num3',
                             'change': 'abs'}],
                'chart': {'title': 'Gini index of household income',
                          'fmt': 'num3',
                          'zero': False,
                          'note': '',
                          'source': 'Census Bureau via FRED',
                          'series': [{'id': 'GINIALLRF', 'label': 'Gini index'}]},
                'what': {'definition': 'The Gini index is a summary measure of income inequality: it compresses '
                                       'the whole income distribution into a single number '
                                       '[[census-ineq-metrics]]. It ranges from 0, perfect equality (everyone '
                                       'receives an equal share), to 1, perfect inequality (one recipient or group '
                                       'receives all the income) [[census-ineq-metrics]].',
                         'formula': 'The Gini is based on the difference between the Lorenz curve (the observed '
                                    'cumulative income distribution) and a perfectly equal distribution '
                                    '[[census-ineq-metrics]].',
                         'why': 'A median can’t show how far apart the top and bottom are; the Gini can.'},
                'glance': [('Who produces it',
                            'U.S. Census Bureau, in <em>Income in the United States</em> [[census-p60-289]]'),
                           ('Data source',
                            'CPS ASEC, used for national trends, with estimates back to 1967 '
                            '[[census-ineq-about]]'),
                           ('How often',
                            'Annual; the 2025 figures were released September 15, 2026 [[census-iphi-2026]]'),
                           ('Other measures',
                            'Quintile income shares, percentile ratios, Theil index, mean log deviation, Atkinson '
                            'measure [[census-ineq-metrics]]')],
                'measured': [('Who produces it',
                              ['The Census Bureau reports income inequality in its annual <em>Income in the United '
                               'States</em> report [[census-p60-289]]. For national trends since the 1960s it uses '
                               'the CPS ASEC, with estimates going back to 1967 [[census-ineq-about]].']),
                             ('How it’s measured',
                              ['Two of the most commonly used measures are the shares of aggregate household '
                               'income received by each quintile and the Gini index [[census-ineq-metrics]]. The '
                               'Census Bureau also produces percentile ratios, the Theil index, the mean '
                               'logarithmic deviation and the Atkinson measure [[census-ineq-metrics]].',
                               'It also measures inequality with equivalence-adjusted income, which takes into '
                               'account the number of people in the household and economies of scale '
                               '[[census-ineq-metrics]], and with post-tax income [[census-p60-289]]. In 2025 the '
                               'Gini was 8.7% lower when calculated with post-tax income than with pretax income '
                               '[[census-iphi-2026]].']),
                             ('Which survey to use',
                              ['CPS ASEC for national trends; the American Community Survey for state, county or '
                               'local inequality; the Survey of Income and Program Participation for the '
                               'distribution of wealth and mobility [[census-ineq-about]].']),
                             ('Known limitations',
                              ['The headline measure uses money income, which is pretax and does not account for '
                               'in-kind transfers [[census-p60-289]]. It shares the CPS ASEC’s lower response '
                               'rates [[census-iphi-2026]]. Year-to-year changes can be too small to be '
                               'statistically significant: the Gini was not significantly different between 2024 '
                               'and 2025 [[census-p60-289]].'])],
                'pending': ['FRED’s GINIALLRF is the Gini for FAMILIES; the report’s headline Gini is for '
                            'households. Find a household Gini series (Census historical table H-4) or label the '
                            'chart “families.”',
                            'Numerical formula for the Gini (e.g., area between the Lorenz curve and the equality '
                            'line) from a Census page.',
                            'Topcoding and other CPS ASEC processing that affects measured inequality.'],
                'links': [('Census Bureau: About Income Inequality',
                           'https://www.census.gov/topics/income-poverty/income-inequality/about.html'),
                          ('Census Bureau: Income Inequality Metrics',
                           'https://www.census.gov/topics/income-poverty/income-inequality/about/metrics.html')],
                'course': [('micro',
                            15,
                            'Poverty and Economic Inequality',
                            '15.4',
                            '15-4-income-inequality-measurement-and-causes',
                            'Income Inequality: Measurement and Causes')]},
 'labor-force-participation': {'fred': ['CIVPART'],
                               'numbers': [{'label': 'Labor force participation rate',
                                            'series': 'CIVPART',
                                            'fmt': 'pct1',
                                            'change': 'pp'}],
                               'chart': {'title': 'Labor force participation rate',
                                         'fmt': 'pct1',
                                         'zero': False,
                                         'note': '',
                                         'source': 'BLS (Current Population Survey) via FRED',
                                         'series': [{'id': 'CIVPART', 'label': 'Participation rate'}]},
                               'what': {'definition': 'The labor force participation rate is the share of the '
                                                      'population that is in the labor force—working or looking '
                                                      'for work. <em>(Official definition to be cited to BLS '
                                                      'documentation.)</em> <strong>Employed:</strong> during the '
                                                      'reference week, did any work at all for pay (at least 1 '
                                                      'hour), worked in their own business, profession or farm, or '
                                                      'worked 15 hours or more unpaid in a family enterprise; or '
                                                      'had a job they were temporarily absent from [[cps-defs]]. '
                                                      'Each employed person is counted only once, even with more '
                                                      'than one job [[cps-defs]]. <strong>Unemployed:</strong> not '
                                                      'employed during the reference week, available for work, and '
                                                      'made specific efforts to find work during the 4-week period '
                                                      'ending with the reference week; people waiting to be '
                                                      'recalled from a layoff need not have been looking '
                                                      '[[cps-defs]]. People waiting to start a new job must have '
                                                      'looked within the last 4 weeks to count as unemployed; '
                                                      'otherwise they are classified as <strong>not in the labor '
                                                      'force</strong> [[cps-defs]].',
                                        'formula': 'Participation rate = (Employed + Unemployed) ÷ Civilian '
                                                   'noninstitutional population age 16+ × 100. <em>(Formula to be '
                                                   'cited to BLS documentation.)</em>',
                                        'why': 'It shows how many people are taking part in the job market at all, '
                                               'not just whether they find work.'},
                               'glance': [('Who produces it',
                                           'The Current Population Survey, sponsored jointly by the Census Bureau '
                                           'and the Bureau of Labor Statistics (BLS) [[cps-home]]; Census '
                                           'interviews households and BLS publishes the labor force statistics '
                                           '[[cps-meth]]'),
                                          ('Data source',
                                           'Household survey: a probability sample of about 60,000 occupied '
                                           'households [[cps-meth]]'),
                                          ('Reference period',
                                           'The week that includes the 12th of the month [[cps-meth]]'),
                                          ('Ages covered', '16 and over, with no upper age limit [[cps-meth]]')],
                               'measured': [('Who is counted',
                                             ['To be interviewed in the CPS, people must be 15 or older and not in '
                                              'the Armed Forces; people in institutions such as prisons, long-term '
                                              'care hospitals and nursing homes are not interviewed [[cps-meth]]. '
                                              'BLS publishes labor force data only for people 16 and over, because '
                                              'those under 16 are limited in their labor market activities by '
                                              'compulsory schooling and child labor laws [[cps-meth]]. There is no '
                                              'upper age limit, and full-time students are treated the same as '
                                              'nonstudents [[cps-meth]].']),
                                            ('How labor force status is decided',
                                             ['Nobody is asked “Are you in the labor force?” Labor force status '
                                              '(employed, unemployed, or not in the labor force) is derived from '
                                              'the answers to several questions [[cps-review]]. One person '
                                              'generally answers for everyone in the household [[cps-meth]].',
                                              '<strong>Employed:</strong> during the reference week, did any work '
                                              'at all for pay (at least 1 hour), worked in their own business, '
                                              'profession or farm, or worked 15 hours or more unpaid in a family '
                                              'enterprise; or had a job they were temporarily absent from '
                                              '[[cps-defs]]. Each employed person is counted only once, even with '
                                              'more than one job [[cps-defs]].',
                                              '<strong>Unemployed:</strong> not employed during the reference '
                                              'week, available for work, and made specific efforts to find work '
                                              'during the 4-week period ending with the reference week; people '
                                              'waiting to be recalled from a layoff need not have been looking '
                                              '[[cps-defs]]. People waiting to start a new job must have looked '
                                              'within the last 4 weeks to count as unemployed; otherwise they are '
                                              'classified as <strong>not in the labor force</strong> '
                                              '[[cps-defs]].']),
                                            ('Weighting',
                                             ['Because the sample can differ by chance from the population in age, '
                                              'race, sex and state of residence—characteristics closely correlated '
                                              'with labor force participation—the estimates are weighted to '
                                              'independent population controls [[cps-weight]].']),
                                            ('Known limitations',
                                             ['<strong>Sampling error:</strong> the CPS is a sample, so monthly '
                                              'figures have a margin of error [[cps-sampling]]. '
                                              '<strong>Response:</strong> the Census Bureau reports response rates '
                                              'averaging around 75 percent [[cps-faq]].',
                                              '<strong>Geography:</strong> CPS data give reliable estimates at the '
                                              'state level and for 12 of the largest metropolitan areas, not for '
                                              'counties [[cps-faq]].'])],
                               'pending': ['BLS’s official definition and formula (from BLS’s own CPS '
                                           'documentation)',
                                           'The Census Bureau’s general glossary defines the participation rate as '
                                           '“the proportion of the population that is in the labor force,” but it '
                                           'is not CPS-specific; use BLS’s CPS definition.',
                                           'Release timing (Employment Situation) and seasonal adjustment, from '
                                           'BLS.'],
                               'links': [('Census Bureau: CPS methodology',
                                          'https://www.census.gov/programs-surveys/cps/technical-documentation/methodology.html'),
                                         ('Census Bureau: CPS subject definitions',
                                          'https://www.census.gov/programs-surveys/cps/technical-documentation/subject-definitions.html'),
                                         ('BLS: Current Population Survey home page', 'https://www.bls.gov/cps/')],
                               'course': [('macro',
                                           8,
                                           'Unemployment',
                                           '8.1',
                                           '8-1-how-economists-define-and-compute-unemployment-rate',
                                           'How Economists Define and Compute Unemployment Rate (labor force '
                                           'participation rate)')]},
 'employment-population-ratio': {'fred': ['EMRATIO'],
                                 'numbers': [{'label': 'Employment-population ratio',
                                              'series': 'EMRATIO',
                                              'fmt': 'pct1',
                                              'change': 'pp'}],
                                 'chart': {'title': 'Employment-population ratio',
                                           'fmt': 'pct1',
                                           'zero': False,
                                           'note': '',
                                           'source': 'BLS (Current Population Survey) via FRED',
                                           'series': [{'id': 'EMRATIO', 'label': 'Employment-population ratio'}]},
                                 'what': {'definition': 'The employment-population ratio is the share of the '
                                                        'population that is employed. <em>(Official definition to '
                                                        'be cited to BLS documentation.)</em> '
                                                        '<strong>Employed:</strong> during the reference week, did '
                                                        'any work at all for pay (at least 1 hour), worked in '
                                                        'their own business, profession or farm, or worked 15 '
                                                        'hours or more unpaid in a family enterprise; or had a job '
                                                        'they were temporarily absent from [[cps-defs]]. Each '
                                                        'employed person is counted only once, even with more than '
                                                        'one job [[cps-defs]].',
                                          'formula': 'Employment-population ratio = Employed ÷ Civilian '
                                                     'noninstitutional population age 16+ × 100. <em>(Formula to '
                                                     'be cited to BLS documentation.)</em>',
                                          'why': 'Unlike the unemployment rate, it isn’t affected by whether '
                                                 'people who lack jobs are still looking.'},
                                 'glance': [('Who produces it',
                                             'The Current Population Survey, sponsored jointly by the Census '
                                             'Bureau and the Bureau of Labor Statistics (BLS) [[cps-home]]; Census '
                                             'interviews households and BLS publishes the labor force statistics '
                                             '[[cps-meth]]'),
                                            ('Data source',
                                             'Household survey: a probability sample of about 60,000 occupied '
                                             'households [[cps-meth]]'),
                                            ('Reference period',
                                             'The week that includes the 12th of the month [[cps-meth]]'),
                                            ('Ages covered', '16 and over, with no upper age limit [[cps-meth]]')],
                                 'measured': [('Who is counted',
                                               ['To be interviewed in the CPS, people must be 15 or older and not '
                                                'in the Armed Forces; people in institutions such as prisons, '
                                                'long-term care hospitals and nursing homes are not interviewed '
                                                '[[cps-meth]]. BLS publishes labor force data only for people 16 '
                                                'and over, because those under 16 are limited in their labor '
                                                'market activities by compulsory schooling and child labor laws '
                                                '[[cps-meth]]. There is no upper age limit, and full-time students '
                                                'are treated the same as nonstudents [[cps-meth]].']),
                                              ('Who counts as employed',
                                               ['Nobody is asked “Are you in the labor force?” Labor force status '
                                                '(employed, unemployed, or not in the labor force) is derived from '
                                                'the answers to several questions [[cps-review]]. One person '
                                                'generally answers for everyone in the household [[cps-meth]].',
                                                '<strong>Employed:</strong> during the reference week, did any '
                                                'work at all for pay (at least 1 hour), worked in their own '
                                                'business, profession or farm, or worked 15 hours or more unpaid '
                                                'in a family enterprise; or had a job they were temporarily absent '
                                                'from [[cps-defs]]. Each employed person is counted only once, '
                                                'even with more than one job [[cps-defs]].',
                                                'People whose only activity was work around their own house or '
                                                'volunteer work are not counted as employed [[cps-defs]].']),
                                              ('Weighting',
                                               ['Because the sample can differ by chance from the population in '
                                                'age, race, sex and state of residence—characteristics closely '
                                                'correlated with labor force participation—the estimates are '
                                                'weighted to independent population controls [[cps-weight]].']),
                                              ('Known limitations',
                                               ['<strong>Sampling error:</strong> the CPS is a sample, so monthly '
                                                'figures have a margin of error [[cps-sampling]]. '
                                                '<strong>Response:</strong> the Census Bureau reports response '
                                                'rates averaging around 75 percent [[cps-faq]].',
                                                '<strong>Geography:</strong> CPS data give reliable estimates at '
                                                'the state level and for 12 of the largest metropolitan areas, not '
                                                'for counties [[cps-faq]].'])],
                                 'pending': ['BLS’s official definition and formula (from BLS’s own CPS '
                                             'documentation)',
                                             'Do NOT use the Census general glossary entry: it defines the ratio '
                                             'for ages 16 to 64 from the American Community Survey, which differs '
                                             'from the CPS-based EMRATIO (16 and over).'],
                                 'links': [('Census Bureau: CPS methodology',
                                            'https://www.census.gov/programs-surveys/cps/technical-documentation/methodology.html'),
                                           ('Census Bureau: CPS subject definitions',
                                            'https://www.census.gov/programs-surveys/cps/technical-documentation/subject-definitions.html'),
                                           ('BLS: Current Population Survey home page',
                                            'https://www.bls.gov/cps/')],
                                 'course': [('macro',
                                             8,
                                             'Unemployment',
                                             '8.1',
                                             '8-1-how-economists-define-and-compute-unemployment-rate',
                                             'How Economists Define and Compute Unemployment Rate')]},
 'discouraged-workers': {'fred': ['LNU05026645'],
                         'numbers': [{'label': 'Discouraged workers (not seasonally adjusted)',
                                      'series': 'LNU05026645',
                                      'fmt': 'thous',
                                      'change': 'pct'}],
                         'chart': {'title': 'Discouraged workers',
                                   'fmt': 'thous',
                                   'zero': True,
                                   'note': 'Not seasonally adjusted, so compare with the same month a year '
                                           'earlier.',
                                   'source': 'BLS (Current Population Survey) via FRED',
                                   'series': [{'id': 'LNU05026645', 'label': 'Discouraged workers'}]},
                         'what': {'definition': 'This series counts people whom the Bureau of Labor Statistics '
                                                'classifies as “Not in Labor Force - Want a Job Now, Marginally '
                                                'Attached, Discouraged Workers” [[fred-lnu05026645]]. They are '
                                                'outside the unemployment rate because, in the CPS, people who are '
                                                'not employed and have not looked for work in the past 4 weeks are '
                                                'not counted as unemployed [[cps-defs]]. (BLS’s own definition of '
                                                '“discouraged” is listed below as still to be added.)',
                                  'formula': 'Discouraged workers are a count (thousands of people), not a rate.',
                                  'why': 'They are jobless people the unemployment rate leaves out.'},
                         'glance': [('Who produces it',
                                     'The Current Population Survey, sponsored jointly by the Census Bureau and '
                                     'the Bureau of Labor Statistics (BLS) [[cps-home]]; Census interviews '
                                     'households and BLS publishes the labor force statistics [[cps-meth]]'),
                                    ('Data source',
                                     'Household survey: a probability sample of about 60,000 occupied households '
                                     '[[cps-meth]]'),
                                    ('Reference period',
                                     'The week that includes the 12th of the month [[cps-meth]]')],
                         'measured': [('How the CPS sorts people',
                                       ['Nobody is asked “Are you in the labor force?” Labor force status '
                                        '(employed, unemployed, or not in the labor force) is derived from the '
                                        'answers to several questions [[cps-review]]. One person generally answers '
                                        'for everyone in the household [[cps-meth]].',
                                        '<strong>Unemployed:</strong> not employed during the reference week, '
                                        'available for work, and made specific efforts to find work during the '
                                        '4-week period ending with the reference week; people waiting to be '
                                        'recalled from a layoff need not have been looking [[cps-defs]]. People '
                                        'waiting to start a new job must have looked within the last 4 weeks to '
                                        'count as unemployed; otherwise they are classified as <strong>not in the '
                                        'labor force</strong> [[cps-defs]].']),
                                      ('Extra questions for people not in the labor force',
                                       ['In a household’s fourth and eighth months in the sample, the CPS asks '
                                        'people who are not in the labor force for additional information on their '
                                        'previous labor force attachment [[cps-collect]].']),
                                      ('Known limitations',
                                       ['<strong>Sampling error:</strong> the CPS is a sample, so monthly figures '
                                        'have a margin of error [[cps-sampling]]. <strong>Response:</strong> the '
                                        'Census Bureau reports response rates averaging around 75 percent '
                                        '[[cps-faq]].',
                                        '<strong>Geography:</strong> CPS data give reliable estimates at the state '
                                        'level and for 12 of the largest metropolitan areas, not for counties '
                                        '[[cps-faq]].'])],
                         'pending': ['BLS definition of discouraged workers and the marginally attached (want a '
                                     'job, available, looked in the past 12 months, not looking because they think '
                                     'no work is available).',
                                     'Whether the questions that identify discouraged workers are asked every '
                                     'month or only in certain rotation months (Census page mentions extra '
                                     'questions in months 4 and 8 only).',
                                     'Why FRED’s series is not seasonally adjusted (BLS).'],
                         'links': [('Census Bureau: CPS methodology',
                                    'https://www.census.gov/programs-surveys/cps/technical-documentation/methodology.html'),
                                   ('Census Bureau: CPS subject definitions',
                                    'https://www.census.gov/programs-surveys/cps/technical-documentation/subject-definitions.html'),
                                   ('BLS: Current Population Survey home page', 'https://www.bls.gov/cps/')],
                         'course': [('macro',
                                     8,
                                     'Unemployment',
                                     '8.1',
                                     '8-1-how-economists-define-and-compute-unemployment-rate',
                                     'How Economists Define and Compute Unemployment Rate (discouraged workers)')]},
 'unemployment-by-group': {'fred': ['UNRATE',
                                    'LNS14000006',
                                    'LNS14000009',
                                    'LNS14000003',
                                    'LNS14032183',
                                    'LNS14000012',
                                    'LNS14000001',
                                    'LNS14000002'],
                           'numbers': [{'label': 'All workers (U-3 unemployment rate)',
                                        'series': 'UNRATE',
                                        'fmt': 'pct1',
                                        'change': 'pp'},
                                       {'label': 'Black or African American',
                                        'series': 'LNS14000006',
                                        'fmt': 'pct1',
                                        'change': 'pp'},
                                       {'label': 'Hispanic or Latino',
                                        'series': 'LNS14000009',
                                        'fmt': 'pct1',
                                        'change': 'pp'},
                                       {'label': 'White', 'series': 'LNS14000003', 'fmt': 'pct1', 'change': 'pp'},
                                       {'label': 'Asian', 'series': 'LNS14032183', 'fmt': 'pct1', 'change': 'pp'},
                                       {'label': 'Ages 16–19',
                                        'series': 'LNS14000012',
                                        'fmt': 'pct1',
                                        'change': 'pp'},
                                       {'label': 'Men, 16 and over',
                                        'series': 'LNS14000001',
                                        'fmt': 'pct1',
                                        'change': 'pp'},
                                       {'label': 'Women, 16 and over',
                                        'series': 'LNS14000002',
                                        'fmt': 'pct1',
                                        'change': 'pp'}],
                           'chart': {'title': 'Unemployment rate by group',
                                     'fmt': 'pct1',
                                     'zero': True,
                                     'note': 'Seasonally adjusted. Teen unemployment is in the table above and in '
                                             'Compare; it runs much higher and would flatten the other lines.',
                                     'source': 'BLS (Current Population Survey) via FRED',
                                     'series': [{'id': 'LNS14000006', 'label': 'Black'},
                                                {'id': 'LNS14000009', 'label': 'Hispanic'},
                                                {'id': 'LNS14000003', 'label': 'White'},
                                                {'id': 'LNS14032183', 'label': 'Asian'},
                                                {'id': 'LNS14000001', 'label': 'Men'},
                                                {'id': 'LNS14000002', 'label': 'Women'}]},
                           'what': {'definition': 'Unemployment rates by group apply the same CPS definitions to '
                                                  'people of a given age, sex, race or Hispanic origin. '
                                                  '<strong>Unemployed:</strong> not employed during the reference '
                                                  'week, available for work, and made specific efforts to find '
                                                  'work during the 4-week period ending with the reference week; '
                                                  'people waiting to be recalled from a layoff need not have been '
                                                  'looking [[cps-defs]]. People waiting to start a new job must '
                                                  'have looked within the last 4 weeks to count as unemployed; '
                                                  'otherwise they are classified as <strong>not in the labor '
                                                  'force</strong> [[cps-defs]]. Race and Hispanic origin are based '
                                                  'on self-identification, and people of Hispanic origin may be of '
                                                  'any race [[cps-defs]].',
                                    'formula': 'Group unemployment rate = Unemployed in the group ÷ Labor force in '
                                               'the group × 100. <em>(Formula to be cited to BLS '
                                               'documentation.)</em>',
                                    'why': 'The overall rate can hide very different job markets for different '
                                           'groups of people.'},
                           'glance': [('Who produces it',
                                       'The Current Population Survey, sponsored jointly by the Census Bureau and '
                                       'the Bureau of Labor Statistics (BLS) [[cps-home]]; Census interviews '
                                       'households and BLS publishes the labor force statistics [[cps-meth]]'),
                                      ('Data source',
                                       'Household survey: a probability sample of about 60,000 occupied households '
                                       '[[cps-meth]]'),
                                      ('Reference period',
                                       'The week that includes the 12th of the month [[cps-meth]]'),
                                      ('Groups',
                                       'Age, sex, race and Hispanic origin, by self-identification [[cps-defs]]')],
                           'measured': [('How groups are defined',
                                         ['People of Hispanic origin are identified by a self-identification '
                                          'question on origin or descent, and may be of any race [[cps-defs]]. '
                                          'Race is also identified by self-identification [[cps-defs]]. '
                                          '<em>(Current CPS race categories are pending: the Census '
                                          'subject-definitions page lists older categories.)</em>']),
                                        ('Weighting by group',
                                         ['Because the sample can differ by chance from the population in age, '
                                          'race, sex and state of residence—characteristics closely correlated '
                                          'with labor force participation—the estimates are weighted to '
                                          'independent population controls [[cps-weight]]. The controls include '
                                          'national population controls for Hispanic and non-Hispanic age-sex '
                                          'categories [[cps-weight]].']),
                                        ('Known limitations',
                                         ['<strong>Sampling error:</strong> the CPS is a sample, so monthly '
                                          'figures have a margin of error [[cps-sampling]]. '
                                          '<strong>Response:</strong> the Census Bureau reports response rates '
                                          'averaging around 75 percent [[cps-faq]].',
                                          '<strong>Geography:</strong> CPS data give reliable estimates at the '
                                          'state level and for 12 of the largest metropolitan areas, not for '
                                          'counties [[cps-faq]].'])],
                           'pending': ['BLS’s official definition and formula (from BLS’s own CPS documentation)',
                                       'Current race categories used in published CPS tables (alone vs. in '
                                       'combination), from BLS.',
                                       'Size of sampling error for small groups (e.g., Asian, teens), from BLS '
                                       'reliability tables.'],
                           'links': [('Census Bureau: CPS methodology',
                                      'https://www.census.gov/programs-surveys/cps/technical-documentation/methodology.html'),
                                     ('Census Bureau: CPS subject definitions',
                                      'https://www.census.gov/programs-surveys/cps/technical-documentation/subject-definitions.html'),
                                     ('BLS: Current Population Survey home page', 'https://www.bls.gov/cps/')],
                           'course': [('macro',
                                       8,
                                       'Unemployment',
                                       '8.2',
                                       '8-2-patterns-of-unemployment',
                                       'Patterns of Unemployment')]},
 'jobless-claims': {'fred': ['ICSA', 'IC4WSA', 'CCSA'],
                    'numbers': [{'label': 'Initial claims (week, seasonally adjusted)',
                                 'series': 'ICSA',
                                 'fmt': 'num0',
                                 'change': 'pct'},
                                {'label': 'Initial claims, 4-week moving average',
                                 'series': 'IC4WSA',
                                 'fmt': 'num0',
                                 'change': 'pct'},
                                {'label': 'Continued claims (insured unemployment)',
                                 'series': 'CCSA',
                                 'fmt': 'num0',
                                 'change': 'pct'}],
                    'chart': {'title': 'Initial jobless claims (weekly)',
                              'fmt': 'num0',
                              'zero': True,
                              'note': 'Weekly, seasonally adjusted. Spring 2020 claims dwarf other weeks, so '
                                      'longer ranges flatten recent ones.',
                              'source': 'U.S. Department of Labor via FRED',
                              'series': [{'id': 'ICSA', 'label': 'Initial claims'},
                                         {'id': 'IC4WSA', 'label': '4-week average'}]},
                    'what': {'definition': 'An <strong>initial claim</strong> is a claim filed by an unemployed '
                                           'individual after a separation from an employer, asking for a '
                                           'determination of basic eligibility for the unemployment insurance (UI) '
                                           'program [[dol-weekly]]. The headline number is the seasonally adjusted '
                                           'count of initial claims in regular state UI programs for the week, '
                                           'published by the U.S. Department of Labor’s Employment and Training '
                                           'Administration (ETA) [[dol-weekly]] [[dol-claims-data]].',
                             'formula': '4-week moving average = the average of the latest four weekly seasonally '
                                        'adjusted initial claims figures, which the release reports alongside the '
                                        'weekly number [[dol-weekly]]. Insured unemployment rate = insured '
                                        'unemployment (continued claims) ÷ covered employment [[dol-weekly]].',
                             'why': 'When layoffs pick up, people file for unemployment benefits right away, so '
                                    'weekly claims are one of the quickest reads on the job market.'},
                    'glance': [('Who produces it',
                                'The U.S. Department of Labor’s Employment and Training Administration '
                                '[[dol-claims-data]], from claims reported by each state’s UI program offices '
                                '[[dol-weekly]]'),
                               ('Data source',
                                'Administrative counts of claims filed with state UI programs, not a survey '
                                '[[dol-weekly]]'),
                               ('How often',
                                'Weekly, Thursdays at 8:30 a.m. Eastern; a different day when Thursday is a '
                                'federal holiday [[dol-claims-arch]]'),
                               ('Lag',
                                'The December 23, 2026 release reported initial claims for the week ending '
                                'December 19 and insured unemployment for the week ending December 12 '
                                '[[dol-weekly]]'),
                               ('Companion series',
                                'Continued claims (insured unemployment), a confirming rather than leading '
                                'indicator [[dol-weekly]]')],
                    'measured': [('What counts as a claim',
                                  ['When an initial claim is filed with a state, certain programmatic activities '
                                   'take place, and these produce activity counts, including the count of initial '
                                   'claims [[dol-weekly]]. A person who has already filed an initial claim and has '
                                   'experienced a week of unemployment then files a <strong>continued '
                                   'claim</strong> to claim benefits for that week [[dol-weekly]]. On a weekly '
                                   'basis, continued claims are also called <strong>insured unemployment</strong> '
                                   '[[dol-weekly]].',
                                   'Continued weeks claimed are all weeks of benefits claimed during the week '
                                   'being reported; they do not count unique individuals [[dol-weekly]]. The '
                                   'headline figures cover regular state programs; claims by former federal '
                                   'civilian employees (UCFE) and newly discharged veterans (UCX) are reported '
                                   'separately [[dol-weekly]].']),
                                 ('Who can claim',
                                  ['Unemployment insurance is a joint state-federal program that provides cash '
                                   'benefits to eligible workers; each state administers a separate UI program, '
                                   'but all states follow the same guidelines established by federal law '
                                   '[[dol-ui-factsheet]]. Benefits are meant as temporary financial assistance to '
                                   'workers who are unemployed through no fault of their own, and each state sets '
                                   'its own additional eligibility requirements [[dol-ui-factsheet]]. Benefits can '
                                   'be paid for a maximum of 26 weeks in most states [[dol-ui-factsheet]].']),
                                 ('Advance figures and revisions',
                                  ['States first report claims taken by the state liable for paying benefits, '
                                   'regardless of where the claimant lived; these are the basis for each week’s '
                                   '<strong>advance</strong> initial and continued claims and come from the ETA '
                                   '538 report [[dol-weekly]]. The following week the figures are revised from a '
                                   'second report, the ETA 539, which counts claimants by state of residence '
                                   '[[dol-weekly]]. That is why advance claims are not directly comparable to the '
                                   'claims reported for prior weeks [[dol-weekly]].',
                                   'At the beginning of each year, together with the new seasonal factors, ETA '
                                   'incorporates revisions to the historical claims series caused by updates to '
                                   'the unadjusted data [[dol-weekly]].']),
                                 ('Seasonal adjustment',
                                  ['Weekly claims rise and fall with the seasons—weather, major holidays, the '
                                   'opening and closing of schools and similar events [[dol-weekly]]. At the '
                                   'beginning of each calendar year, the Bureau of Labor Statistics gives ETA a '
                                   'set of seasonal factors to apply to the unadjusted data during that year '
                                   '[[dol-weekly]]. ETA cautions that these weekly administrative data are '
                                   'difficult to seasonally adjust, making the series subject to some volatility '
                                   '[[dol-weekly]]—one reason to watch the 4-week moving average.',
                                   'An example: in the week ending December 19, 2026, unadjusted initial claims '
                                   'rose by 10,517 (5.0 percent), and the seasonal factors had expected an '
                                   'increase of 10,513 (5.0 percent) [[dol-weekly]], so the seasonally adjusted '
                                   'figure was unchanged at 181,000 [[dol-weekly]].']),
                                 ('Why economists watch it',
                                  ['ETA calls the count of initial claims a <strong>leading economic '
                                   'indicator</strong> because it is an indication of emerging labor market '
                                   'conditions [[dol-weekly]]. Continued claims are not a leading indicator—they '
                                   'roughly coincide with economic cycles at their peaks and lag at cycle '
                                   'troughs—but they provide confirming evidence of the direction of the U.S. '
                                   'economy [[dol-weekly]]. ETA describes initial claims as measuring emerging '
                                   'unemployment [[dol-claims-data]].']),
                                 ('Release timing',
                                  ['The UI Weekly Claims News Release is published each week on Thursday at 8:30 '
                                   'a.m. Eastern; exceptions occur when a Thursday falls on a federal holiday '
                                   '[[dol-claims-arch]]. ETA’s list of exceptions includes Wednesday, December 23, '
                                   '2026, and Wednesday, November 24, 2027 [[dol-claims-arch]]. The most recent '
                                   'release is always at dol.gov/ui/data.pdf [[dol-claims-arch]].'])],
                    'pending': ['How BLS estimates the weekly seasonal factors (DOL links to a BLS page, which '
                                'this project does not fetch).',
                                'Which day each claims week ends, and the reference week for continued claims, '
                                'from DOL’s own documentation.',
                                'How the coverage of UI claims compares with the household-survey unemployment '
                                'count.',
                                'Typical size of the week-after revisions to advance claims.',
                                'Start date of the national weekly claims history, from ETA.'],
                    'links': [('U.S. Department of Labor: Unemployment Insurance Weekly Claims (latest release, '
                               'PDF)',
                               'https://www.dol.gov/ui/data.pdf'),
                              ('ETA: Unemployment Insurance Weekly Claims Data',
                               'https://oui.doleta.gov/unemploy/claims.asp'),
                              ('ETA: Weekly claims archives and publication schedule',
                               'https://oui.doleta.gov/unemploy/claims_arch.asp')],
                    'course': [('macro',
                                8,
                                'Unemployment',
                                '8.1',
                                '8-1-how-economists-define-and-compute-unemployment-rate',
                                'How Economists Define and Compute Unemployment Rate'),
                               ('macro',
                                8,
                                'Unemployment',
                                '8.3',
                                '8-3-what-causes-changes-in-unemployment-over-the-short-run',
                                'What Causes Changes in Unemployment over the Short Run (cyclical unemployment)')]},
 'recessions': {'fred': ['USREC'],
                'numbers': [],
                'what': {'definition': 'The recession shading on this site comes from FRED’s USREC series, an '
                                       'interpretation of the U.S. business cycle expansion and contraction dates '
                                       'published by the National Bureau of Economic Research (NBER) '
                                       '[[fred-usrec]]. The NBER identifies the months and quarters of turning '
                                       'points—business cycle <strong>peaks</strong> and <strong>troughs</strong> '
                                       '[[fred-usrec]].',
                         'formula': 'USREC = 1 in a recession month, 0 in an expansion month; a recession starts '
                                    'in the month after a peak and ends in the month of the trough [[fred-usrec]].',
                         'why': 'Knowing when recessions began and ended lets you line up any other indicator '
                                'against the business cycle and see how it behaves in good times and bad.'},
                'glance': [('Whose dates', 'The National Bureau of Economic Research (NBER) [[fred-usrec]]'),
                           ('Chart series', 'FRED’s USREC: monthly, 1 = recession, 0 = expansion [[fred-usrec]]'),
                           ('Convention',
                            'From the period after the peak through the trough (the “trough method”) '
                            '[[fred-usrec]]')],
                'measured': [('From NBER dates to chart shading',
                              ['The NBER identifies months and quarters of turning points without saying on which '
                               'day within the period they occurred [[fred-usrec]]. FRED therefore adopts an '
                               'arbitrary convention for where a turning point falls, and that convention does not '
                               'reflect any judgment by the NBER’s Business Cycle Dating Committee [[fred-usrec]].',
                               'FRED offers three versions of its recession series [[fred-usrec]]. USREC uses the '
                               '<strong>trough method</strong>: the peak is not shaded but the trough is, and this '
                               'is the method used on FRED graphs [[fred-usrec]]. The midpoint method, which '
                               'shades both the peak and the trough periods, is the one the St. Louis Fed uses in '
                               'its own publications [[fred-usrec]].']),
                             ('What the NBER says',
                              ['The NBER’s own pages on how it defines a recession and dates turning points could '
                               'not be retrieved for this page, so its definition, its procedure and the most '
                               'recent peak and trough are listed as pending rather than stated.'])],
                'pending': ['The NBER’s definition of a recession and how the Business Cycle Dating Committee '
                            'decides on dates (nber.org/research/business-cycle-dating and its procedure FAQ: the '
                            'site returned HTTP 403 to curl).',
                            'The most recent business cycle peak and trough in the NBER’s US Business Cycle '
                            'Expansions and Contractions table (not reachable; data.nber.org is blocked from this '
                            'session).',
                            'How long after a turning point the NBER typically announces it.',
                            'Whether the NBER dates are ever revised.'],
                'links': [('NBER: Business Cycle Dating', 'https://www.nber.org/research/business-cycle-dating'),
                          ('NBER: Business Cycle Dating Procedure, Frequently Asked Questions',
                           'https://www.nber.org/research/business-cycle-dating/business-cycle-dating-procedure-frequently-asked-questions'),
                          ('NBER: US Business Cycle Expansions and Contractions',
                           'https://www.nber.org/research/data/us-business-cycle-expansions-and-contractions'),
                          ('FRED: NBER based Recession Indicators (USREC)',
                           'https://fred.stlouisfed.org/series/USREC')],
                'course': [('macro',
                            6,
                            'The Macroeconomic Perspective',
                            '6.3',
                            '6-3-tracking-real-gdp-over-time',
                            'Tracking Real GDP over Time (business cycles, peaks and troughs; Table 6.7)')],
                'recession_table': True},
 'sahm-rule': {'fred': ['SAHMREALTIME'],
               'numbers': [{'label': 'Sahm rule indicator (percentage points)',
                            'series': 'SAHMREALTIME',
                            'fmt': 'num2',
                            'change': 'abs'}],
               'chart': {'title': 'Sahm rule recession indicator',
                         'fmt': 'num2',
                         'zero': True,
                         'note': 'Percentage points. A reading of 0.50 or more is the rule’s recession signal.',
                         'source': 'Claudia Sahm via FRED',
                         'series': [{'id': 'SAHMREALTIME', 'label': 'Sahm rule indicator'}]},
               'what': {'definition': 'The Sahm rule recession indicator signals the start of a recession when the '
                                      'three-month moving average of the national unemployment rate (U-3) rises by '
                                      '0.50 percentage points or more relative to the minimum of the three-month '
                                      'averages from the previous 12 months [[fred-sahm]]. FRED lists Claudia Sahm '
                                      'as the source of the series [[fred-sahm]].',
                        'formula': 'Sahm indicator = (3-month average unemployment rate) − (lowest 3-month average '
                                   'unemployment rate in the previous 12 months). A value of 0.50 percentage '
                                   'points or more signals a recession [[fred-sahm]].',
                        'why': 'It turns one familiar number, the unemployment rate, into a simple yes-or-no '
                               'warning sign that anyone can check.'},
               'glance': [('Who produces it',
                           'Source: Claudia Sahm; published on FRED by the Federal Reserve Bank of St. Louis '
                           '[[fred-sahm]]'),
                          ('Built from',
                           'The national unemployment rate (U-3), as it was available in each month [[fred-sahm]]'),
                          ('Signal', '0.50 percentage points or more [[fred-sahm]]'),
                          ('How often', 'Monthly; percentage points, seasonally adjusted [[fred-sahm]]')],
               'measured': [('How it is computed',
                             ['Take the three-month moving average of the national unemployment rate (U-3); '
                              'compare it with the lowest of the three-month averages from the previous 12 months; '
                              'a rise of 0.50 percentage points or more signals the start of a recession '
                              '[[fred-sahm]].']),
                            ('Why “real time”',
                             ['This version is based on “real-time” data: the unemployment rate, and its recent '
                              'history, as they were available in a given month [[fred-sahm]]. FRED notes that the '
                              'BLS revises the unemployment rate each year at the beginning of January, when the '
                              'December rate for the prior year is published; revisions to seasonal factors can '
                              'affect estimates in recent years, and otherwise the unemployment rate does not '
                              'revise [[fred-sahm]].']),
                            ('A signal, not an official date',
                             ['The recession dates used for shading on this site are the NBER’s, as interpreted by '
                              'FRED [[fred-usrec]]—see Recessions.'])],
               'pending': ['When and where Claudia Sahm proposed the rule, and its historical track record (not on '
                           'the FRED series page).',
                           'How the real-time series differs from the current-vintage Sahm series (SAHMCURRENT).',
                           'Start date of the SAHMREALTIME series and its release timing after the jobs report.'],
               'links': [('FRED: Real-time Sahm Rule Recession Indicator',
                          'https://fred.stlouisfed.org/series/SAHMREALTIME')],
               'course': [('macro',
                           8,
                           'Unemployment',
                           '8.3',
                           '8-3-what-causes-changes-in-unemployment-over-the-short-run',
                           'What Causes Changes in Unemployment over the Short Run (cyclical unemployment)'),
                          ('macro',
                           6,
                           'The Macroeconomic Perspective',
                           '6.3',
                           '6-3-tracking-real-gdp-over-time',
                           'Tracking Real GDP over Time (recessions)')]},
 'consumer-sentiment': {'fred': ['UMCSENT'],
                        'numbers': [{'label': 'Index of Consumer Sentiment',
                                     'series': 'UMCSENT',
                                     'fmt': 'index1',
                                     'change': 'pct'}],
                        'chart': {'title': 'University of Michigan Index of Consumer Sentiment',
                                  'fmt': 'index1',
                                  'zero': False,
                                  'note': '',
                                  'source': 'University of Michigan Surveys of Consumers via FRED',
                                  'series': [{'id': 'UMCSENT', 'label': 'Consumer sentiment'}]},
                        'what': {'definition': 'The <strong>Index of Consumer Sentiment</strong> is the headline '
                                               'measure of the University of Michigan’s Surveys of Consumers, '
                                               'which are conducted by the university’s Survey Research Center '
                                               '[[umich-desc]]. It is derived from five survey questions '
                                               '[[umich-calc]] about personal finances, business conditions and '
                                               'buying conditions—the survey’s three broad areas [[umich-desc]].',
                                 'formula': 'For each of the five questions, relative score = percent giving '
                                            'favorable replies − percent giving unfavorable replies + 100, rounded '
                                            'to a whole number. Index = (sum of the five relative scores) ÷ 6.7558 '
                                            '+ 2.0, where 6.7558 is the 1966 base-period total and 2.0 is a '
                                            'constant that corrects for sample design changes from the 1950s '
                                            '[[umich-calc]].',
                                 'why': 'How households feel about their own finances and the economy can shape '
                                        'whether they make big purchases, so their answers are watched as an early '
                                        'read on spending.'},
                        'glance': [('Who produces it',
                                    'Surveys of Consumers, Survey Research Center, University of Michigan; founded '
                                    'in 1946 by George Katona [[umich-desc]]'),
                                   ('Data source',
                                    'A monthly survey of about 1,000 interviews, from a random sample of postal '
                                    'addresses [[umich-desc]] [[umich-faq]]'),
                                   ('Interview method',
                                    'Web interviews since July 2024; phone before that [[umich-web2024]]'),
                                   ('How often',
                                    'Monthly: preliminary mid-month, final at the end of the month [[umich-desc]], '
                                    'at 10 a.m. ET [[umich-home]]'),
                                   ('Three indexes',
                                    'Consumer Sentiment, Current Economic Conditions and Consumer Expectations '
                                    '[[umich-calc]]')],
                        'measured': [('Who runs the survey',
                                      ['The Surveys of Consumers are conducted by the Survey Research Center at '
                                       'the University of Michigan and were founded in 1946 by George Katona '
                                       '[[umich-desc]]. This is a university survey, not a government statistic. '
                                       'According to the Survey Research Center, measures of consumer expectations '
                                       'from the survey are included in the Leading Indicator Composite Index '
                                       'created by the U.S. Department of Commerce’s Bureau of Economic Analysis '
                                       'and in the OECD Composite Leading Indicator for the United States '
                                       '[[umich-desc]].']),
                                     ('Who is interviewed',
                                      ['The sample is a simple random sample selected from a list of all postal '
                                       'addresses in the 48 coterminous states and the District of Columbia, '
                                       'designed to be nationally representative [[umich-faq]]; households in '
                                       'Alaska and Hawaii are excluded [[umich-desc]]. The target population is '
                                       'adults aged 18 and older [[umich-web2024]]. About 1,000 interviews are '
                                       'conducted each month [[umich-desc]], and the survey uses a rotating panel '
                                       'design [[umich-web2024]].',
                                       'Each monthly survey has about 50 core questions [[umich-desc]]; the '
                                       'sentiment index uses five of them [[umich-calc]]. Respondents are also '
                                       'asked to explain in their own words why they hold their views '
                                       '[[umich-desc]].']),
                                     ('How the index is calculated',
                                      ['The five questions ask whether the family is better or worse off '
                                       'financially than a year ago, whether it expects to be better or worse off '
                                       'a year from now, whether the country will have good or bad times '
                                       'financially in the next twelve months, whether the next five years or so '
                                       'will bring continuous good times or widespread unemployment or depression, '
                                       'and whether now is a good or bad time to buy major household items '
                                       '[[umich-calc]].',
                                       'Each question’s relative score is the percent giving favorable replies '
                                       'minus the percent giving unfavorable replies, plus 100 [[umich-calc]]. The '
                                       'five scores are summed, divided by the 1966 base-period total of 6.7558, '
                                       'and a constant of 2.0 is added [[umich-calc]]. The constant has changed: '
                                       'none was added until 1972:4 (except for 1972:1), it was 2.7 through '
                                       '1981:11, and it has been 2.0 since 1981:12 [[umich-calc]]. The Index of '
                                       'Current Economic Conditions and the Index of Consumer Expectations are '
                                       'calculated by the same procedure [[umich-calc]].']),
                                     ('Preliminary and final readings',
                                      ['Preliminary results are published mid-month and final results at the end '
                                       'of the month [[umich-desc]]. The preliminary reading targets about 420 '
                                       'cases; as of 2025, the final reading typically reflects about 1,000 '
                                       'interviews [[umich-faq]]. Interviewing normally begins the Tuesday before '
                                       'the previous month’s final release; preliminary interviews run through the '
                                       'Monday before the preliminary release, and final interviews through the '
                                       'Monday before the final release [[umich-rel2027]]. For example, interviews '
                                       'for the final December 2026 reading were completed between November 17 and '
                                       'December 14 [[umich-home]].',
                                       'The next release is preliminary January 2027 data on Friday, January 8, '
                                       '2027, at 10 a.m. ET [[umich-home]]; the January final follows on January '
                                       '22 [[umich-rel2027]].']),
                                     ('A change in interview method, 2024',
                                      ['The survey has changed how it reaches people several times: in-person '
                                       'interviewing from 1952 to 1977, telephone interviewing from 1978, and '
                                       'cell-phone random digit dialing from 2015 [[umich-web2024]]. Between April '
                                       'and July 2024 it moved to web interviews with address-based sampling, '
                                       'phasing the change in over four months: 25 percent web in April, half in '
                                       'May, 75 percent in June, and all web from July’s preliminary release '
                                       '[[umich-web2024]].',
                                       'Seven years of parallel web and phone collection showed a 0.97 time-series '
                                       'correlation for the Index of Consumer Sentiment [[umich-web2024]], but web '
                                       'answers on the Current Conditions Index ran consistently lower than '
                                       '(though parallel to) phone answers [[umich-web2024]]. The Survey Research '
                                       'Center recommended a more conservative approach to interpreting changes '
                                       'during the transition [[umich-web2024]]. <strong>Compare readings across '
                                       '2024 with care.</strong>'])],
                        'pending': ['Whether the index is seasonally adjusted (FRED labels UMCSENT not seasonally '
                                    'adjusted; not confirmed on a University of Michigan page).',
                                    'What the 1966 base period means for the index level (FRED labels the units '
                                    '“Index 1966:Q1=100”; the university’s calculation note says only “1966 base '
                                    'period total”).',
                                    'Sampling error or margin of error for the monthly index.',
                                    'Survey response rates.'],
                        'links': [('University of Michigan: Surveys of Consumers',
                                   'https://www.sca.isr.umich.edu/'),
                                  ('Surveys of Consumers: Survey Information (technical documentation)',
                                   'https://data.sca.isr.umich.edu/survey-info.php'),
                                  ('Surveys of Consumers: Index Calculations (PDF)',
                                   'https://data.sca.isr.umich.edu/fetchdoc.php?docid=24770')],
                        'course': [('macro',
                                    11,
                                    'The Aggregate Demand/Aggregate Supply Model',
                                    '11.4',
                                    '11-4-shifts-in-aggregate-demand',
                                    'Shifts in Aggregate Demand (consumer confidence; mentions the University of '
                                    'Michigan survey)')]}}

for _d in _DETAILS.values():
    _d["course"] = [(oxm if b == "micro" else ox)(ch, t, sec, slug, note) for b, ch, t, sec, slug, note in _d["course"]]
