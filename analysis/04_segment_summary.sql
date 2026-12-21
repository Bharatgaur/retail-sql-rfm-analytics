SELECT
    segment,
    COUNT(*) AS customers,
    ROUND(100.0 * COUNT(*) / (SELECT COUNT(*) FROM customer_segments), 1) AS pct_customers,
    ROUND(SUM(monetary), 0) AS revenue,
    ROUND(100.0 * SUM(monetary) / (SELECT SUM(monetary) FROM customer_segments), 1) AS pct_revenue
FROM customer_segments
GROUP BY segment
ORDER BY revenue DESC;