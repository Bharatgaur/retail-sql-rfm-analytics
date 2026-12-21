DROP TABLE IF EXISTS dim_product;
CREATE TABLE dim_product AS
SELECT product_id, category_pt, category_en, name_length, photos_qty, weight_g
FROM clean_products;

DROP TABLE IF EXISTS dim_seller;
CREATE TABLE dim_seller AS
SELECT seller_id, seller_city AS city, seller_state AS state
FROM raw_sellers;