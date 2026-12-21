DROP TABLE IF EXISTS fact_sales;

CREATE TABLE fact_sales AS
SELECT
    i.order_id,
    i.item_no,
    o.customer_unique_id,
    i.product_id,
    i.seller_id,
    DATE(o.purchase_ts) AS order_date,
    i.price,
    i.freight,
    o.delivery_days,
    o.is_late,
    r.review_score
FROM clean_order_items i
JOIN clean_orders o ON o.order_id = i.order_id
LEFT JOIN clean_reviews r ON r.order_id = i.order_id
WHERE o.is_delivered = 1;