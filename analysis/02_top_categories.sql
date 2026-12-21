SELECT
    p.category_en AS category,
    COUNT(DISTINCT f.order_id) AS orders,
    ROUND(SUM(f.price), 0) AS revenue,
    ROUND(100.0 * SUM(f.price) / (SELECT SUM(price) FROM fact_sales), 1) AS pct_of_revenue
FROM fact_sales f
JOIN dim_product p ON p.product_id = f.product_id
GROUP BY 1
ORDER BY revenue DESC
LIMIT 10;