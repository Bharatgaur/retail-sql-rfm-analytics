# Query tuning: index on fact_sales(customer_unique_id)

Query: total price for one customer (SELECT SUM(price) FROM fact_sales WHERE customer_unique_id = ?), run 200 times on SQLite.

| | Query plan | Time for 200 lookups |
|---|---|---|
| Before index | SCAN fact_sales | 7.932 s |
| After index | SEARCH fact_sales USING INDEX idx_fact_customer | 0.017 s |

The index turns a full table scan into a direct lookup (about 470 times faster in this run).
Measured with src/tune_demo.py on a laptop; exact times vary by machine.
The index is created by sql/12_indexes.sql as part of the pipeline.