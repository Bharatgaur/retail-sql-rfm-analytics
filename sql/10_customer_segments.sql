DROP TABLE IF EXISTS customer_segments;

CREATE TABLE customer_segments AS
SELECT
    *,
    CASE
        WHEN f_score >= 2 AND r_score >= 3 THEN 'Repeat active'
        WHEN f_score >= 2 THEN 'Repeat lapsed'
        WHEN r_score >= 4 AND m_score >= 4 THEN 'New big spender'
        WHEN r_score >= 4 THEN 'New customer'
        WHEN r_score <= 2 AND m_score >= 4 THEN 'At-risk big spender'
        WHEN r_score <= 2 THEN 'Lost'
        ELSE 'Average one-time'
    END AS segment
FROM customer_scores;