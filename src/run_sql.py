import sqlite3
import sys

db = sqlite3.connect("data/processed/olist.db")
for path in sys.argv[1:]:
    db.executescript(open(path, encoding="utf-8").read())
    print("ran", path)
db.commit()
db.close()