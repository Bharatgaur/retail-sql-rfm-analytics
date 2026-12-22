# Olist E-commerce: SQL Pipeline, RFM Segments and Power BI Dashboard

An end-to-end analytics project on the public Olist Brazilian e-commerce dataset. Nine raw tables are cleaned and modelled in SQL (SQLite), customers are segmented with RFM and K-Means, a delivery-versus-review question is tested statistically, and the results are delivered as a Power BI dashboard, an Excel pack and a short business memo. Every dashboard total is cross-checked against the SQL output.

## Headline results

| Metric | Value |
|---|---|
| Revenue (delivered orders, item price) | 13,220,248.93 BRL |
| Delivered orders | 96,470 |
| Unique customers | 93,350 |
| Average order value | 137.04 BRL |
| Late deliveries | 7,826 (about 8.1%) |

- **Late delivery and reviews:** average review 2.57 for late orders against 4.29 for on-time orders (Mann-Whitney U, p < 0.001, rank-biserial -0.55). This is an association in observational data, not proof of cause.
- **Repeat buying is rare:** only 3.0% of customers (2,801) bought more than once. Repeat rate after a late first order was 2.98% against 4.07% (chi-square p = 0.0025, small effect).
- **Revenue is concentrated:** two RFM segments (New big spender, At-risk big spender) are 30.2% of customers and 58.1% of revenue. The top 10 categories give 62.4% of revenue.
- **Forecast:** in an 8-month rolling backtest, ARIMA(1,1,0) had MAPE 6.9% against 8.5% for a naive forecast. It was better in 5 of 8 months, so the gain is only suggestive. No seasonality is modelled.
- **Query tuning:** one index on `fact_sales(customer_unique_id)` cut 200 lookups from 7.93 s to 0.017 s (about 470 times faster, shown with EXPLAIN QUERY PLAN).

The full write-up is in [docs/business_memo.md](docs/business_memo.md).

## Data

- Source: [Brazilian E-Commerce Public Dataset by Olist](https://www.kaggle.com/datasets/olistbr/brazilian-ecommerce) on Kaggle (9 CSV files, orders from 2016 to 2018).
- Licence: CC BY-NC-SA 4.0. Data credit: Olist. This repository is a non-commercial portfolio project. The raw CSVs and the SQLite database are not committed (see `.gitignore`).

## Design

- **Star schema:** `fact_sales` (one row per item of a delivered order, 110,189 rows) with `dim_customer`, `dim_product` and `dim_seller`.
- **Customer key:** `customer_unique_id`. In the source, `customer_id` changes with every order, so it cannot identify a returning customer.
- **Revenue:** item price on delivered orders only. Freight is kept as a separate column.
- **RFM:** fixed snapshot date (last order date plus one day). Recency and monetary use `NTILE(5)`, frequency uses 1 / 2 / 3+. Named segments are assigned with `CASE`.
- **Cohorts:** first-purchase month with activity by month offset.
- **Clustering:** K-Means on scaled recency, capped frequency and log monetary value. k = 4 chosen from elbow and silhouette (0.367).

## Repository layout

```
sql/        12 pipeline files: clean -> fact and dimensions -> RFM scores -> segments -> cohorts -> index
analysis/   5 read-only queries (monthly revenue, top categories, late vs review, segment and cohort summaries)
src/        Python scripts: load, data-quality checks, build_db, query tuning, statistical tests, clustering, forecast, BI export
tests/      pytest checks for the pipeline
docs/       data quality report, tuning, statistical tests, clustering, forecast reports
bi/         Power BI dashboard (olist_dashboard.pbix) and Excel pack (olist_summary.xlsx)
```

## How to run

1. Download the Olist CSV files from Kaggle and put them in `data/raw/`.
2. Install the packages: `pandas`, `scipy`, `scikit-learn`, `statsmodels`, `matplotlib`, `openpyxl`, `pytest`.
3. Build the database (loads the raw tables, then runs every file in `sql/` in order):

```
python src/build_db.py
```

4. Run the tests:

```
pytest
```

5. Optional: run a query and print the result.

```
python src/show.py analysis/04_segment_summary.sql
```

6. Optional: export the tables for Power BI and rebuild the Excel pack (`src/export_for_bi.py`, `src/export_excel_pack.py`).

## Tests

`tests/test_pipeline.py` has 10 checks, among them: no order is lost in cleaning, one review per order, no duplicate fact rows, fact revenue equals the source, `dim_customer` is unique, every fact row has a customer, product and seller, every customer has exactly one segment, and segment revenue adds up to fact revenue.

## Limits

- Observational data. Findings show association, not cause.
- Only 3% of customers are repeat buyers, so the frequency part of RFM is weak and `NTILE` creates ties.
- 2016 is sparse and the data effectively ends in August 2018, so the first and last months look small.
- Only delivered orders are counted. Cancelled and unavailable orders are excluded.
- There is no cost or margin data, so "high value" means revenue, not profit.
- Review average differs by method: 4.29 / 2.57 in SQL (one review per order) and about 4.2 / 2.5 in Power BI (averaged per item).
- The forecast uses 20 monthly points and has no seasonality, so it will probably understate the November peak.

## Credit

Dataset by Olist, shared under CC BY-NC-SA 4.0.
