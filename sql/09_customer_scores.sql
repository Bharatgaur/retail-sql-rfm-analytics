DROP TABLE IF EXISTS customer_scores;

CREATE TABLE customer_scores AS
SELECT
    customer_unique_id,
    recency_days,
    frequency,
    monetary,
    NTILE(5) OVER (ORDER BY recency_days DESC) AS r_score,
    CASE WHEN frequency >= 3 THEN 3
         WHEN frequency = 2 THEN 2
         ELSE 1 END AS f_score,
    NTILE(5) OVER (ORDER BY monetary) AS m_score
FROM customer_rfm;