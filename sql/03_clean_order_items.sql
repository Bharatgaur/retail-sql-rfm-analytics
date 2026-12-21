DROP TABLE IF EXISTS clean_order_items;

CREATE TABLE clean_order_items AS
SELECT
    i.order_id,
    i.order_item_id AS item_no,
    i.product_id,
    i.seller_id,
    i.price,
    i.freight_value AS freight,
    i.price + i.freight_value AS line_total
FROM raw_order_items i;