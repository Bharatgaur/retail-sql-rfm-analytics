import sqlite3
from pathlib import Path
import pandas as pd

con = sqlite3.connect("data/processed/olist.db")
out = Path("data/processed/bi")
out.mkdir(parents=True, exist_ok=True)

for t in ["fact_sales", "dim_customer", "dim_product", "dim_seller", "customer_segments"]:
    df = pd.read_sql(f"SELECT * FROM {t}", con)
    df.to_csv(out / f"{t}.csv", index=False)
    print(t, len(df))

totals = pd.read_sql(
    """SELECT ROUND(SUM(price), 2) AS revenue,
              COUNT(DISTINCT order_id) AS orders,
              COUNT(DISTINCT customer_unique_id) AS customers,
              ROUND(SUM(price) / COUNT(DISTINCT order_id), 2) AS avg_order_value
       FROM fact_sales""",
    con,
)
print(totals.to_string(index=False))
totals.to_csv(out / "sql_totals.csv", index=False)
con.close()