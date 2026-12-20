# Dash Dashboards (Plotly)

Interactive web dashboards built with [Plotly Dash](https://dash.plotly.com/) — turning the portfolio's datasets and models into tools a non-programmer can explore. Both apps run fully offline after installation, need no API keys, and reuse CSV datasets already in this repository.

## Live demo

**[Open the housing dashboard live](https://amirmzvj.github.io/amir-mahdi-zeynali-machine-learning-portfolio-/)** — a redesigned static in-browser version of the housing app (dark map, filters, regional insights, district table and ML prediction with presets, no install needed), published with GitHub Pages from `docs/`. Its in-browser Gradient Boosting model (test R² = 0.776, MAE = $37.2k) is lighter than the Dash app's server-side HistGradientBoosting model below.

**[Open the Vision Lab live](https://amirmzvj.github.io/amir-mahdi-zeynali-machine-learning-portfolio-/vision-lab.html)** — a second live demo on the same GitHub Pages site: an interactive computer-vision playground (edge detection, Otsu/adaptive thresholding, morphology, HSV segmentation, before/after wipe, own-image upload processed locally), implemented in pure JavaScript/Canvas with no server.

**[Open the Titanic dashboard live](https://amirmzvj.github.io/amir-mahdi-zeynali-machine-learning-portfolio-/titanic.html)** — a third live demo on the same GitHub Pages site: the static in-browser version of the Titanic data-exploration app below (all 891 passengers embedded, class/sex/age-group filters, live KPI cards and Plotly survival charts, no install needed).

## Apps

| App | What it does | Data | Port |
|---|---|---|---|
| [Housing price dashboard](housing-price-dashboard/app.py) | Filter 20,640 California districts by income, house age and rooms; KPI cards, location scatter and value histogram update live; a prediction panel estimates median house value from 8 sliders | `machine-learning/data/california_housing.csv` | 8050 |
| [Data exploration dashboard](data-exploration-dashboard/app.py) | Interactive EDA on the Titanic dataset: pick X/Y/colour columns and chart type (scatter, box, histogram, bar), with summary statistics and a correlation heatmap | `preprocessing/data/titanic.csv` | 8051 |
| [01 — Dash fundamentals](01-dash-fundamentals.ipynb) | Executed notebook explaining layout, `dcc` components and callbacks, with a directly tested callback function | — | — |

## Model in the housing dashboard

A `HistGradientBoostingRegressor` is trained at startup on an 80% split and evaluated on the held-out 20%: **test R² = 0.835, MAE = 0.311 ($31.1k)** — the same figures reported in the [machine-learning housing notebook](../machine-learning/01-housing-price-regression.ipynb). The metrics are displayed in the app header, and predictions come from that trained model, not from a lookup.

## How to run

```bash
cd dash
pip install -r requirements.txt

cd housing-price-dashboard
python app.py        # http://127.0.0.1:8050

# in a second terminal:
cd ../data-exploration-dashboard
python app.py        # http://127.0.0.1:8051
```

Data paths are resolved relative to each `app.py` file, so the apps work when launched from their own folder (as above) or from anywhere else. Both apps expose `server = app.server`, so they can be served by a WSGI server (e.g. gunicorn) in production.

## Layout (no screenshots in-repo)

Binary images are not committed to this repository, so the layouts are described instead:

- **Housing:** title and model-metrics line → four KPI cards (districts shown, median value, median income, median house age) → filter panel with three range sliders → location scatter (longitude/latitude, coloured by value, sized by population) beside a value histogram → prediction panel with eight feature sliders and a live predicted price.
- **Titanic EDA:** title and survival-rate line → control panel (X, Y and colour dropdowns + chart-type radio) → main chart → summary-statistics table beside a Pearson correlation heatmap.

## Techniques shown

- Multi-output callbacks (one filter change updates cards + two figures)
- Live ML inference inside a callback, with honest held-out metrics
- Dynamic chart construction from user-selected columns and chart type
- `DataTable` summary statistics and correlation heatmap
- Responsive flex layouts with inline styling, no extra CSS framework
- Callback functions kept as plain Python so they can be unit-tested without a browser

## Limitations

Callbacks execute server-side, so each interaction is a round-trip; the housing map samples 4,000 districts to stay responsive. State is in-memory per session — a production deployment would add caching, authentication and a WSGI server.
