DROP TABLE IF EXISTS dim_customer;

CREATE TABLE dim_customer AS
SELECT customer_unique_id, city, state
FROM (
    SELECT
        c.customer_unique_id,
        c.customer_city AS city,
        c.customer_state AS state,
        ROW_NUMBER() OVER (
            PARTITION BY c.customer_unique_id
            ORDER BY o.order_purchase_timestamp DESC
        ) AS rn
    FROM raw_customers c
    JOIN raw_orders o ON o.customer_id = c.customer_id
)
WHERE rn = 1;