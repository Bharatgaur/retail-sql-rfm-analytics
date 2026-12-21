import sqlite3
import time

con = sqlite3.connect("data/processed/olist.db")
cid = con.execute(
    "SELECT customer_unique_id FROM fact_sales LIMIT 1 OFFSET 50000"
).fetchone()[0]
Q = "SELECT SUM(price) FROM fact_sales WHERE customer_unique_id = ?"


def run(label):
    print(label)
    for row in con.execute("EXPLAIN QUERY PLAN " + Q, (cid,)):
        print("   plan:", row[3])
    start = time.perf_counter()
    for _ in range(200):
        con.execute(Q, (cid,)).fetchone()
    print(f"   200 lookups: {time.perf_counter() - start:.3f} s")


con.execute("DROP INDEX IF EXISTS idx_fact_customer")
run("BEFORE index")
con.execute("CREATE INDEX idx_fact_customer ON fact_sales(customer_unique_id)")
run("AFTER index")
con.close()