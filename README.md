# Economic Indicators

A single page of U.S. economic indicators for Broward College ECO2013 (macro) and ECO2023 (micro):
current numbers with 10-year charts, plain-English definitions, and a sourced explanation of how
each indicator is measured.

Live page: https://fenick-fau.github.io/econ-indicators/

## How it works

- `.github/workflows/update.yml` runs every weekday at 10 a.m. Eastern (and on every push or manual run):
  it fetches data from the FRED API, commits it to `data/`, rebuilds the page, checks anchors and
  redeploys GitHub Pages.
- If a series can't be fetched, its last good data are kept; the page shows their date and lists
  the failure at the top.
- `content/` holds the text: `catalog.py` (all sections and their permanent ids), `details.py`
  (full content), `sources.py` (cited documentation), `series.py` (FRED series).
- `scripts/build.py` renders everything into a single static `site/index.html` (inline SVG charts,
  works without JavaScript).

## Setup

1. Get a free FRED API key: https://fred.stlouisfed.org/docs/api/api_key.html
2. Repo Settings → Secrets and variables → Actions → New repository secret: `FRED_API_KEY`.
3. Repo Settings → Pages → Source: **GitHub Actions**.
4. Actions → "Update data and deploy" → Run workflow.

## Linking from slides

Link to `https://fenick-fau.github.io/econ-indicators/#<id>`, for example `#cpi` or `#unemployment-rate`.
Each finished section also has `#<id>-numbers`, `#<id>-what`, `#<id>-measured` (opens the
methodology panel automatically) and `#<id>-course`. See `anchors.txt` for the full list.

## Local

```
FRED_API_KEY=... python scripts/fetch_fred.py
python scripts/build.py          # writes site/index.html
python -m unittest discover tests
python scripts/check_anchors.py
```

Data: FRED, Federal Reserve Bank of St. Louis, and the agencies cited on the page.
