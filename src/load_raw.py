import sqlite3
from pathlib import Path
import pandas as pd

RAW = Path("data/raw")
DB = Path("data/processed/olist.db")
DB.parent.mkdir(parents=True, exist_ok=True)

con = sqlite3.connect(DB)
for f in sorted(RAW.glob("*.csv")):
    table = "raw_" + f.stem.replace("olist_", "").replace("_dataset", "")
    df = pd.read_csv(f)
    df.to_sql(table, con, if_exists="replace", index=False)
    n = con.execute(f"SELECT COUNT(*) FROM {table}").fetchone()[0]
    print(f"{table}: {n} rows (csv had {len(df)})")
con.close()