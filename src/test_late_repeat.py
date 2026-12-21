import sqlite3
import pandas as pd
from scipy import stats

con = sqlite3.connect("data/processed/olist.db")
df = pd.read_sql(
    """
    WITH ranked AS (
        SELECT customer_unique_id, is_late, purchase_ts,
               ROW_NUMBER() OVER (PARTITION BY customer_unique_id
                                  ORDER BY purchase_ts, order_id) AS rn,
               COUNT(*) OVER (PARTITION BY customer_unique_id) AS n_orders
        FROM clean_orders
        WHERE is_delivered = 1
    )
    SELECT is_late, CASE WHEN n_orders > 1 THEN 1 ELSE 0 END AS repeat_buyer
    FROM ranked
    WHERE rn = 1 AND purchase_ts >= '2017-01-01' AND purchase_ts < '2018-02-01'
    """,
    con,
)

table = pd.crosstab(df.is_late, df.repeat_buyer)
print(table)

rates = df.groupby("is_late").repeat_buyer.mean() * 100
print("repeat rate % by first order late (0 = on time, 1 = late):")
print(rates.round(2).to_string())

chi2, p, dof, expected = stats.chi2_contingency(table)
print(f"chi-square={chi2:.2f}, dof={dof}, p-value={p:.3g}")