# Statistical tests

Significance level: 0.05. Data: delivered orders only (fact_sales and clean tables).

## 1. Is late delivery associated with lower review scores?
- Test: Mann-Whitney U (review score is ordinal, not normal). Script: src/test_late_review.py
- Result: late orders (n = 7,661) average 2.57; on-time orders (n = 88,163) average 4.29.
  Difference -1.73 points (95% CI -1.77 to -1.69), p < 0.001, rank-biserial effect size -0.55 (large).
- Assumptions: one review per order (latest kept); orders treated as independent (about 3% of customers ordered more than once).
- Limit: observational data. Late orders may differ in other ways (distance, seller), so this shows association, not cause.

## 2. Are customers with a late first order less likely to buy again?
- Test: chi-square test of independence on a 2x2 table. Script: src/test_late_repeat.py
- Sample: customers whose first delivered order was between 2017-01-01 and 2018-01-31, so everyone had at least 6 months to return.
- Result: repeat rate 4.07% after an on-time first order (1,863 of 45,719) versus 2.98% after a late one (97 of 3,252).
  Chi-square = 9.14, 1 degree of freedom, p = 0.0025.
- Assumptions: all expected cell counts are above 5; customers are independent; "repeat" means another delivered order at any later time in the data.
- Limit: the effect is small (about 1.1 percentage points). Late delivery is one factor among many.