# Retail Sales Analytics — Power BI

A complete Power BI portfolio project: star-schema semantic model, Power Query (M) transformations, a documented DAX measure library, and a three-page report design for retail sales performance (2023–2025).

**[▶ Live interactive preview](https://amirmzvj.github.io/amir-mahdi-zeynali-machine-learning-portfolio-/power-bi.html)** — a browser replica of the Executive Overview page, computed from the same data. The full model, M scripts and DAX live in this folder.

**Second Power BI project:** [Football Intelligence](football/README.md) — sports analytics (Elo, xG, player percentiles, Monte Carlo title simulation) with its own [live preview](https://amirmzvj.github.io/amir-mahdi-zeynali-machine-learning-portfolio-/football.html).

> **Honesty note:** the dataset is **synthetic** (deterministic, fixed seed 42) with realistic patterns — seasonality (Nowruz, summer, Nov/Dec peaks), ~22–28% annual growth, category-specific margins, campaign discounting and returns. A `.pbix` file is binary, so it is not stored in this Git repository; everything needed to rebuild it in Power BI Desktop in ~30 minutes is included below (data + M + DAX + page-by-page visual spec).

## Headline results (computed from the data, returns excluded)

| KPI | Value |
|---|---:|
| Order lines | 47,179 |
| Orders | 28,780 |
| Buying customers | 2,431 |
| Units sold | 75,856 |
| Total sales | $11,985,465 |
| Total profit | $2,013,220 |
| Profit margin | 16.8% |
| Avg order value | $416 |
| Return rate (orders) | 3.3% |
| 2025 vs 2024 sales (YoY) | +28.3% ($4,906,478 vs $3,825,292) |
| Best category | Electronics ($6,043,555) |
| Best region | Central ($4,949,565) |

Key insight the report surfaces: **Electronics drives ~50% of revenue but only ~6.7% margin after discounting**, while Beauty & Health earns ~41% margin on a small base — the classic revenue-vs-profit trade-off the Product page is designed to expose. [`validate_kpis.ipynb`](validate_kpis.ipynb) reproduces every number above from the CSVs with pandas.

## Semantic model (star schema)

```mermaid
erDiagram
    dim_date     ||--o{ fact_sales : date_key
    dim_product  ||--o{ fact_sales : product_key
    dim_customer ||--o{ fact_sales : customer_key
    dim_store    ||--o{ fact_sales : store_key
    fact_sales {
        int order_line_id PK
        int order_id
        int date_key FK
        int product_key FK
        int customer_key FK
        int store_key FK
        int quantity
        float unit_price
        float discount_pct
        float unit_cost
        int is_return
        float sales_amount
        float profit_amount
    }
    dim_product  { int product_key PK  string category  string subcategory  string brand }
    dim_customer { int customer_key PK  string segment  string city  string region }
    dim_store    { int store_key PK  string store_name  string city  string region }
    dim_date     { int date_key PK  date date  int year  int quarter  string year_month }
    target_sales { string year_month  float target_sales }
```

### Relationships

| From (one) | To (many) | Key | Cardinality | Cross-filter |
|---|---|---|---|---|
| `dim_date` | `fact_sales` | `date_key` | 1 → * | Single |
| `dim_product` | `fact_sales` | `product_key` | 1 → * | Single |
| `dim_customer` | `fact_sales` | `customer_key` | 1 → * | Single |
| `dim_store` | `fact_sales` | `store_key` | 1 → * | Single |
| `target_sales` | — (disconnected) | `year_month` via `TREATAS` in DAX | — | — |

Mark `dim_date` as the date table (`dim_date[date]`) to enable time intelligence. Hide all `*_key` columns from report view; sort `month_name` by `month`, `weekday_name` by `weekday`.

## Data dictionary

| Table | Rows | Grain / notes |
|---|---:|---|
| `data/fact_sales.csv` | 47,179 | One row per order line. `sales_amount = quantity × unit_price × (1 − discount_pct)`; `profit_amount = sales_amount − quantity × unit_cost`; `is_return = 1` lines are excluded from sales/profit measures. |
| `data/dim_product.csv` | 120 | 6 categories × 20 products, brand, list price, unit cost. |
| `data/dim_customer.csv` | 2,500 | Segment (Consumer/Corporate/Home Office/Student), Iranian city + region, age group, join date. Names are anonymised IDs. |
| `data/dim_store.csv` | 12 | Flagship/Express stores in Tabriz, Tehran, Isfahan, Shiraz, Mashhad, Ahvaz, Karaj. |
| `data/dim_date.csv` | 1,096 | 2023-01-01 → 2025-12-31 calendar; fiscal year starts 1 April (project convention). Also generatable in M — see `power-query/dim_date.pq`. |
| `data/target_sales.csv` | 36 | Monthly sales target = prior-year month × 1.15. |

## What's in this folder

| Path | Contents |
|---|---|
| `data/` | Star-schema CSVs (synthetic, seed 42) |
| `power-query/*.pq` | Power Query (M) for every table: explicit typing, key de-duplication, fact guardrails, generated date table |
| `dax/measures.dax` | 25+ documented measures: core KPIs, YoY/MoM/YTD/rolling-3M, target attainment, RANKX category rank, top product, new vs returning customers, dynamic title |
| `validate_kpis.ipynb` | Executed pandas notebook reproducing the headline KPIs from the CSVs |
| `../docs/power-bi.html` | Live editorial data-story preview of the report (scroll narrative, same numbers) |

## Report design (3 pages, 1280×720, light editorial theme)

Theme — matched to the live preview so the PBIX and the web story look like one
product: warm off-white page background `#FAF7F1`, ink-navy text `#16233F`,
coral accent `#FF4B26`, electric-blue secondary `#2545D3`, muted grey-blue
`#5B6A82` for secondary text. Fonts: **Fraunces** (serif) for page titles and
KPI numbers, **Inter** for labels and body. Generous whitespace, one hero
visual per page, direct data labels instead of legends where possible, minimal
gridlines. In Power BI Desktop: View → Themes → Customize current theme, set
the colours above; page background `#FAF7F1` at 0% transparency.

### Page 1 — Executive Overview
- **KPI cards (top row):** Total Sales, Total Profit, Profit Margin %, Orders, Avg Order Value, YoY Sales % (conditional font colour: green ≥ 0, red < 0).
- **Line + column combo:** x = `dim_date[year_month]`, columns = Total Sales, line = Sales Rolling 3M; second line = Target Sales (dashed).
- **Bar chart:** Total Sales by `dim_product[category]`, data bars / colour saturation by Profit Margin %.
- **Bar chart:** Total Sales by `dim_store[region]` with Category Sales Share % as tooltip.
- **Gauge / bullet:** Sales Target Attainment % for the selected period.
- **Slicers:** Year, Category, Region, Segment (dropdown style, sync across pages).
- **Bookmark:** "Reset filters" button clearing all slicers.

### Page 2 — Product & Category
- **Matrix:** Category → Subcategory rows; Total Sales, Profit Margin %, Units Sold, Avg Discount %, Category Sales Rank; conditional background on margin (red < 10%, amber 10–25%, green > 25%).
- **Scatter:** x = Avg Discount %, y = Profit Margin %, size = Total Sales, legend = Category — shows discount erosion (Electronics bottom-right).
- **Top-10 table:** Product Name, Total Sales, Profit Margin % (visual-level Top N filter), drill-through to a Product Detail page filtered by product.
- **Decomposition tree:** Total Profit by Category → Brand → Subcategory.

### Page 3 — Customer & Region
- **Map / filled bar:** Total Sales by `dim_customer[city]` (Tabriz, Tehran, Isfahan, Shiraz, Mashhad, Ahvaz, Karaj).
- **Donut:** Total Sales by Segment; **column chart:** New vs Returning Customers by `year_month`.
- **Table:** Region, Customers, Sales per Customer, Return Rate % (conditional icon set).
- **Drill-through:** right-click a region → Customer Detail page (segment × age group matrix).

Interactions: cross-highlighting on all visuals, drill-through pages for Product and Region, slicer sync, reset bookmark, dynamic page title from the `[Report Title]` measure.

## Rebuild the PBIX in ~30 minutes

1. Install **Power BI Desktop** (free, Microsoft Store).
2. **Get Data → Text/CSV** for each file in `data/` (or paste each `power-query/*.pq` into a blank query's Advanced Editor and set `FolderPath`). Name queries exactly `fact_sales`, `dim_product`, `dim_customer`, `dim_store`, `dim_date`, `target_sales`.
3. **Model view:** create the four 1→* relationships from the table above; mark `dim_date` as date table; hide key columns; set sort-by columns.
4. **Modeling → New measure:** paste measures from `dax/measures.dax` one by one (format: currency `$#,##0`, percentages `0.0%`).
5. **Report view:** set page size 16:9, background `#FAF7F1` (light editorial theme above), then build the three pages from the visual spec above; add slicers and sync them (View → Sync slicers).
6. Add the reset bookmark (View → Bookmarks → capture with slicers cleared) and drill-through pages (right-click page tab → Drill-through, add `product_name` / `region` fields).
7. **File → Save** as `Retail-Sales-Analytics.pbix`. Optional: publish to Power BI Service and pin the Executive Overview to a dashboard.

## Skills demonstrated

Star-schema modelling · Power Query (M) typing/cleaning/date-table generation · DAX time intelligence, `TREATAS`, `RANKX`, iterator (`SUMX`) measures, new-vs-returning customer logic · report UX (slicers, bookmarks, drill-through, conditional formatting, dynamic titles) · KPI validation with pandas.

---

# Retail Intelligence — Advanced Analytics (v2)

An advanced analytics layer on the same star schema, computed for real in
[`advanced_analytics.ipynb`](advanced_analytics.ipynb) (executed, outputs
embedded) and exported to [`data/derived/`](data/derived/) so every table can
be loaded into Power BI next to the star schema. Matching DAX:
[`dax/advanced_measures.dax`](dax/advanced_measures.dax). The
[live preview](https://amirmzvj.github.io/amir-mahdi-zeynali-machine-learning-portfolio-/power-bi.html)
is an editorial scroll story — "Half the revenue comes from one fifth of
customers" — walking through Sales & Forecast · Customers (RFM + Cohort) ·
Products (Pareto) · The Discount Trap · What-If Simulator · Methods, in the
light Fraunces/Inter theme described above.

## Results (all computed from the CSVs, returns excluded)

### RFM segmentation (quintile scores, as of 2025-12-31)

| Segment | Customers | Customer share | Revenue | Revenue share | Avg recency | Avg orders |
|---|---:|---:|---:|---:|---:|---:|
| Champions | 499 | 20.5% | $5,991,591 | **50.0%** | 16 d | 28.3 |
| Loyal | 594 | 24.4% | $2,954,367 | 24.6% | 41 d | 12.4 |
| At Risk | 325 | 13.4% | $1,535,463 | 12.8% | 161 d | 11.2 |
| Lost / Hibernating | 644 | 26.5% | $878,955 | 7.3% | 325 d | 3.2 |
| New / Promising | 208 | 8.6% | $344,842 | 2.9% | 19 d | 4.1 |
| Potential | 161 | 6.6% | $280,247 | 2.3% | 64 d | 4.1 |

Champions + Loyal = 44.9% of customers and 74.6% of revenue. At Risk holds
12.8% of historical revenue — the win-back audience. In Power BI: treemap of
`rfm_segments[revenue]` by segment, scatter of `rfm_customers[recency]` vs
`[monetary]`, measures `[Champions Revenue Share %]`, `[RFM Avg Recency Days]`.

### Cohort retention

First-purchase cohorts, % buying again by month-age. Average retention:
M1 14.2%, M3 12.1%, M6 14.8%, M12 18.8% — a loyal core keeps returning while
most first-time buyers never repeat, so acquisition quality matters more than
volume. In Power BI: unpivot `cohort_retention` (cohort × month-age) in Power
Query and use a matrix with conditional background as the heatmap;
`[Retention Month 6 %]` as a KPI card.

### Sales forecast (6 months, with backtest)

Log-linear trend + seasonal month effects, chosen after comparing against
Holt-Winters (backtest MAPE ≈ 11%) and seasonal-naive-with-growth (8.1%).
Backtest (train 30 months → predict last 6): **MAPE 5.7%**.
Forecast 2026-01 → 2026-06 total: **$2,766,216** (95% interval in
`data/derived/forecast_monthly.csv`). In Power BI: line chart over
`forecast_monthly[year_month]` with actual/forecast values and lower/upper as
the interval band, or the native Analytics → Forecast pane on monthly
`[Total Sales]`; `[Forecast Next 6M Total]` as a card.

### Anomaly detection

Monthly residual outliers vs the forecast model: 2024-05 (+$30.6k above
expected, z = +1.98) and 2024-12 (−$31.0k, z = −1.81). Daily: 5 days with
|z| > 3 vs the 28-day rolling median (worst 2025-04-22: $1,745 vs $11,461
median — investigate POS/closure before trusting that day).

### ABC / Pareto

Class A = **35 of 120 products → 79.7% of revenue**; B = 38 products → 15.2%;
C = 47 products → 5.1%. Top 3 electronics accessories alone ≈ 24% of sales.
DAX: `[Product Cumulative Share %]` + `[ABC Class]` work without derived
tables; `pareto_top30.csv` feeds the combo chart directly.

### Market basket (honest negative result)

Category co-occurrence within orders: **every pair lift < 1** (best:
Electronics + Sports & Outdoors, lift 0.70, support 4.8%). Categories
co-occur *less* than independence, so there is no strong cross-sell bundle in
this data — the report states that instead of inventing one. Measures:
`[Basket Lift]`, `[Basket Support %]`, `[Basket Confidence %]`.

### Discount elasticity

Quantity barely responds to discount (log-quantity slope ≈ 0.013 ≈ 0), while
margin collapses by band: 0–5% → 28.2% margin, 10–15% → 20.5%,
20–30% → 8.2%, **30%+ → −7.5% (loss-making, 6.6% of sales)**. Discounting is
destroying profit, not buying volume — the single most actionable finding.

### Churn-risk proxy

427 repeat customers silent > 180 days = **$834,750 (7.0%) of historical
revenue at risk**. Measures: `[At-Risk Customers]`,
`[At-Risk Historical Revenue]`; recency buckets in
`data/derived/churn_recency_buckets.csv`.

### What-if simulator (DAX parameters)

Three disconnected parameter tables (Modeling → New parameter):
`Price Change %` (−20%…+20%), `Discount Change` (−10…+10 pts),
`Traffic Change %` (−30%…+50%). Assumptions are stated in the DAX file:
price elasticity −1.2 (assumed), discount volume response = measured slope
≈ 0, traffic scales volume linearly. `[Simulated Sales]`,
`[Simulated Profit]`, `[Simulated Margin %]` and `[WhatIf Title]` drive the
scenario page; a field parameter ("Metric Selector") switches the trend
visual between Sales / Profit / Orders / AOV.

## Advanced skills demonstrated

RFM & cohort analysis · forecasting with honest backtesting and intervals ·
anomaly detection · ABC/Pareto · association-rule lift · elasticity analysis ·
churn-risk proxies · DAX what-if parameters, field parameters and dynamic
titles · Python-to-Power-BI derived-table workflow.
