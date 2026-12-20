DROP TABLE IF EXISTS clean_orders;

CREATE TABLE clean_orders AS
SELECT
    o.order_id,
    c.customer_unique_id,
    o.order_status,
    o.order_purchase_timestamp AS purchase_ts,
    o.order_delivered_customer_date AS delivered_ts,
    o.order_estimated_delivery_date AS estimated_ts,
    o.order_estimated_delivery_date AS estimated_ts,
    CASE WHEN o.order_status = 'delivered'
              AND o.order_delivered_customer_date IS NOT NULL
         THEN 1 ELSE 0 END AS is_delivered,
    CASE WHEN o.order_status = 'delivered'
              AND o.order_delivered_customer_date IS NOT NULL
         THEN julianday(o.order_delivered_customer_date)
              - julianday(o.order_purchase_timestamp) END AS delivery_days,
    CASE WHEN o.order_status = 'delivered'
              AND o.order_delivered_customer_date > o.order_estimated_delivery_date
         THEN 1 ELSE 0 END AS is_late

FROM raw_orders o
JOIN raw_customers c ON c.customer_id = o.customer_id;