SELECT
    o.is_late,
    COUNT(*) AS orders,
    ROUND(AVG(r.review_score), 2) AS avg_review_score
FROM clean_orders o
JOIN clean_reviews r ON r.order_id = o.order_id
WHERE o.is_delivered = 1
GROUP BY o.is_late;