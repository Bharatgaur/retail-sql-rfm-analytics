# Olist E-commerce: Revenue, Delivery and Customer Memo

**Audience:** e-commerce operations lead (hypothetical stakeholder)
**Data:** Olist Brazilian E-commerce public dataset (CC BY-NC-SA 4.0), orders from Sep 2016 to Oct 2018. The data effectively ends in Aug 2018.
**Scope:** delivered orders only. Revenue is item price in BRL; freight is reported separately.

## Headline numbers

| Metric | Value |
|---|---|
| Revenue | 13,220,248.93 BRL |
| Delivered orders | 96,470 |
| Unique customers | 93,350 |
| Average order value | 137.04 BRL |
| Late deliveries | 7,826 (about 8.1% of delivered orders) |

All figures were computed in SQL and cross-checked in Power BI and Excel; the totals match.

## What the data shows

1. **Growth, with one clear peak.** Monthly revenue grew from about 1.1 lakh BRL in Jan 2017 to 8 to 9.8 lakh BRL through 2018. November 2017 is the peak at 987,648 BRL (7,288 orders). A Black Friday effect is a plausible reason, but this analysis did not verify it.
2. **Revenue is concentrated.** The top 10 product categories bring 62.4% of revenue (health_beauty 9.3%, watches_gifts 8.8%, bed_bath_table 7.7%). Sao Paulo is the largest state by a wide margin (roughly 5M of the 13.22M BRL in the dashboard).
3. **Late delivery goes with much lower review scores.** Average review is 2.57 for late orders (n = 7,661) against 4.29 for on-time orders (n = 88,163). The difference is statistically strong (Mann-Whitney U, p < 0.001; rank-biserial -0.55; mean difference -1.73, 95% CI -1.77 to -1.69). This is an association from observational data, not proof that lateness causes the low score.
4. **Late first orders have slightly fewer repeat purchases.** 2.98% (97 of 3,252) against 4.07% (1,863 of 45,719); chi-square p = 0.0025. The effect is small.
5. **Almost all customers buy once.** Only 3.0% (2,801) are repeat customers. Month-1 cohort retention is 0.49%.
6. **A small group carries the revenue.** Two RFM segments, New big spender and At-risk big spender, are 30.2% of customers and 58.1% of revenue. K-Means (k = 4, silhouette 0.367) agrees: one cluster of recent high spenders is 35% of customers and 61.5% of revenue.
7. **Short-term forecast.** In an 8-month rolling backtest, ARIMA(1,1,0) had a MAPE of 6.9%, against 8.5% for a naive forecast and 10.7% for drift. It beat naive in 5 of 8 months, so the result is only suggestive. The 3-month forecast is about 850k BRL per month with a wide 80% interval.

## Recommendations (proposals to test, not proven effects)

1. **Protect delivery reliability.** Late orders are about 8% of volume and carry the lowest reviews. Start with the sellers and states where lateness is highest, and measure review score before and after.
2. **Re-engage the At-risk big spenders.** This segment has 13,769 customers and 28.8% of revenue. Run a campaign against a holdout group so the lift can be measured.
3. **Work on the second purchase.** With 3% repeat buyers, even a small lift in repeat rate is worth more than another acquisition push. Test a post-delivery offer.
4. **Plan for November separately.** The forecast does not model seasonality and will probably understate the November peak.

## Limits of this analysis

- Observational data; no causal claims.
- Repeat purchases are only 3%, so the frequency part of RFM is weak, and NTILE scoring creates ties.
- 2016 is sparse and the data ends in Aug 2018, so edge months look small.
- Only delivered orders are counted; cancelled and unavailable orders are excluded.
- No cost or margin data, so "high value" means revenue, not profit.
- The review average differs slightly by method: 4.29 / 2.57 in SQL (one review per order) against about 4.2 / 2.5 in Power BI (averaged per item).
- The forecast uses 20 monthly points and no seasonality.

## Reproduce

Run `python src/build_db.py` to rebuild the database, `pytest` for the 10 pipeline tests, and open `bi/olist_dashboard.pbix` for the dashboard. Data credit: Olist, CC BY-NC-SA 4.0.
