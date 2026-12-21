import sqlite3
import sys

con = sqlite3.connect("data/processed/olist.db")
cur = con.execute(open(sys.argv[1], encoding="utf-8").read())
print([d[0] for d in cur.description])
for row in cur.fetchall():
    print(row)
con.close()