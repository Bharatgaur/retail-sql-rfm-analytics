DROP TABLE IF EXISTS cohort_activity;

CREATE TABLE cohort_activity AS
WITH first_order AS (
    SELECT customer_unique_id, MIN(order_date) AS first_date
    FROM fact_sales
    GROUP BY 1
),
activity AS (
    SELECT DISTINCT
        customer_unique_id,
        CAST(STRFTIME('%Y', order_date) AS INTEGER) * 12
          + CAST(STRFTIME('%m', order_date) AS INTEGER) AS month_idx
    FROM fact_sales
)
SELECT
    STRFTIME('%Y-%m', f.first_date) AS cohort,
    a.month_idx
      - (CAST(STRFTIME('%Y', f.first_date) AS INTEGER) * 12
         + CAST(STRFTIME('%m', f.first_date) AS INTEGER)) AS month_offset,
    COUNT(DISTINCT a.customer_unique_id) AS customers
FROM first_order f
JOIN activity a ON a.customer_unique_id = f.customer_unique_id
WHERE f.first_date >= '2017-01-01' AND f.first_date < '2018-02-01'
GROUP BY 1, 2;