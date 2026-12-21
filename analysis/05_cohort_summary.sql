SELECT
    month_offset,
    SUM(customers) AS customers,
    ROUND(100.0 * SUM(customers)
          / (SELECT SUM(customers) FROM cohort_activity WHERE month_offset = 0), 2) AS pct_of_month0
FROM cohort_activity
WHERE month_offset BETWEEN 0 AND 6
GROUP BY month_offset
ORDER BY month_offset;