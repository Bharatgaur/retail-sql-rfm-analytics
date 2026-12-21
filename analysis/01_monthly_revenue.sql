SELECT
    STRFTIME('%Y-%m', order_date) AS month,
    COUNT(DISTINCT order_id) AS orders,
    ROUND(SUM(price), 0) AS revenue,
    ROUND(SUM(price) / COUNT(DISTINCT order_id), 1) AS avg_order_value
FROM fact_sales
GROUP BY 1
ORDER BY 1;