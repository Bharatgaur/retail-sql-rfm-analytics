DROP TABLE IF EXISTS clean_products;

CREATE TABLE clean_products AS
SELECT
    p.product_id,
    COALESCE(p.product_category_name, 'unknown') AS category_pt,
    COALESCE(t.product_category_name_english, 'unknown') AS category_en,
    p.product_name_lenght AS name_length,
    p.product_photos_qty AS photos_qty,
    p.product_weight_g AS weight_g
FROM raw_products p
LEFT JOIN raw_product_category_name_translation t
       ON t.product_category_name = p.product_category_name;