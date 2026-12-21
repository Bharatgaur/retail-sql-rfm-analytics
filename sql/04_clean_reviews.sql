DROP TABLE IF EXISTS clean_reviews;

CREATE TABLE clean_reviews AS
SELECT order_id, review_score, review_creation_date AS review_date
FROM (
    SELECT
        order_id,
        review_score,
        review_creation_date,
        ROW_NUMBER() OVER (
            PARTITION BY order_id
            ORDER BY review_answer_timestamp DESC, review_id
        ) AS rn
    FROM raw_order_reviews
)
WHERE rn = 1;