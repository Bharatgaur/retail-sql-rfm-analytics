# Data quality report: Olist Brazilian E-commerce (raw)

Source: Olist Brazilian E-commerce Public Dataset (Kaggle), licence CC BY-NC-SA 4.0.
Loaded into SQLite as raw_* tables; row counts match the CSV files.

## Tables
| Table | Rows |
|---|---|
| customers | 99,441 |
| geolocation | 1,000,163 |
| order_items | 112,650 |
| order_payments | 103,886 |
| order_reviews | 99,224 |
| orders | 99,441 |
| products | 32,951 |
| sellers | 3,095 |
| category translation | 71 |

## Findings
- Orders span 2016-09-04 to 2018-10-17. 2016 is sparse and Oct 2018 is partial.
- Status: 96,478 delivered, 1,107 shipped, 625 canceled, 609 unavailable, 314 invoiced, 301 processing, 5 created, 2 approved.
- customer_id is new for every order; the real customer key is customer_unique_id (96,096 unique, so about 3% of customers ordered again).
- 775 orders have no items (reason not yet checked).
- 8 delivered orders have no delivery date.
- 547 orders have more than one review.
- 610 products have no category; 13 categories have no English translation.
- geolocation has 261,831 duplicate rows.
- Missing: review title 87,656 and message 58,247; order_approved_at 160; carrier date 1,783; customer delivery date 2,965.
- Column name product_name_lenght is misspelled in the source data.

## Planned cleaning rules (P1-02)
- Revenue analysis uses delivered orders only; other statuses are kept in a separate flag.
- Customers are identified by customer_unique_id.
- Reviews: keep one review per order (latest).
- Unknown categories are labelled "unknown".
- Geolocation: one row per zip prefix.
- Fix column spellings in the clean layer only; raw tables stay unchanged.