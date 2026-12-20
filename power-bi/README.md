# Retail Sales Analytics — Power BI

A complete Power BI portfolio project: star-schema semantic model, Power Query (M) transformations, a documented DAX measure library, and a three-page report design for retail sales performance (2023–2025).

**[▶ Live interactive preview](https://amirmzvj.github.io/amir-mahdi-zeynali-machine-learning-portfolio-/power-bi.html)** — a browser replica of the Executive Overview page, computed from the same data. The full model, M scripts and DAX live in this folder.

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
| `../docs/power-bi.html` | Live interactive preview of the Executive Overview page |

## Report design (3 pages, 1280×720, dark navy `#0B1226` + amber `#FFC456` + teal `#2DD4BF`)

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
5. **Report view:** set page size 16:9, background `#0B1226`, then build the three pages from the visual spec above; add slicers and sync them (View → Sync slicers).
6. Add the reset bookmark (View → Bookmarks → capture with slicers cleared) and drill-through pages (right-click page tab → Drill-through, add `product_name` / `region` fields).
7. **File → Save** as `Retail-Sales-Analytics.pbix`. Optional: publish to Power BI Service and pin the Executive Overview to a dashboard.

## Skills demonstrated

Star-schema modelling · Power Query (M) typing/cleaning/date-table generation · DAX time intelligence, `TREATAS`, `RANKX`, iterator (`SUMX`) measures, new-vs-returning customer logic · report UX (slicers, bookmarks, drill-through, conditional formatting, dynamic titles) · KPI validation with pandas.
