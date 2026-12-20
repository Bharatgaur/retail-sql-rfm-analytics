# Requirements: Olist e-commerce SQL and RFM analytics

## Goal
Help a marketplace team understand revenue, customers and delivery quality, and decide which customers to target.

## Business questions
1. How do revenue, orders and average order value change month by month?
2. Which product categories and states bring the most revenue?
3. How many customers buy again, and how does retention look by first-purchase month (cohorts)?
4. Which customer segments exist by Recency, Frequency and Monetary value (RFM)?
5. Does late delivery lower the review score?
6. What does the next 8 weeks of revenue look like (simple forecast with a backtest)?

## Scope
- Data: Olist Brazilian E-commerce, 9 tables, SQLite database built by a single command.
- Revenue means item price (freight reported separately), delivered orders only.
- Customer means customer_unique_id.

## Deliverables
- SQL files for cleaning, star schema, KPIs, cohorts and RFM
- Python for tests, statistics, clustering and forecast
- Power BI and Excel files whose totals match the SQL
- A short business memo and a README with measured results

## Success criteria
- Every number in the memo can be traced to a SQL query or script in the repo.
- Dashboard totals match SQL totals.
- Limits are stated (about 3% repeat customers, sparse 2016, partial Oct 2018).