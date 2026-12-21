DROP TABLE IF EXISTS customer_rfm;

CREATE TABLE customer_rfm AS
SELECT
    customer_unique_id,
    CAST(JULIANDAY((SELECT DATE(MAX(order_date), '+1 day') FROM fact_sales))
         - JULIANDAY(MAX(order_date)) AS INTEGER) AS recency_days,
    COUNT(DISTINCT order_id) AS frequency,
    ROUND(SUM(price), 2) AS monetary
FROM fact_sales
GROUP BY customer_unique_id;