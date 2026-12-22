import sqlite3
import pandas as pd
from pathlib import Path

db = Path("data/processed/olist.db")
out = Path("bi/olist_summary.xlsx")

queries = {
    "monthly_revenue": """
        SELECT STRFTIME('%Y-%m', order_date) AS year_month,
               ROUND(SUM(price), 2) AS revenue,
               COUNT(DISTINCT order_id) AS orders
        FROM fact_sales
        GROUP BY year_month
        ORDER BY year_month
    """,
    "top_categories": """
        SELECT p.category_en, ROUND(SUM(f.price), 2) AS revenue
        FROM fact_sales f
        JOIN dim_product p ON f.product_id = p.product_id
        GROUP BY p.category_en
        ORDER BY revenue DESC
        LIMIT 10
    """,
    "segments": """
        SELECT segment, COUNT(*) AS customers
        FROM customer_segments
        GROUP BY segment
        ORDER BY customers DESC
    """,
}

conn = sqlite3.connect(db)
with pd.ExcelWriter(out) as writer:
    for name, sql in queries.items():
        pd.read_sql_query(sql, conn).to_excel(writer, sheet_name=name, index=False)
conn.close()
print("saved", out)