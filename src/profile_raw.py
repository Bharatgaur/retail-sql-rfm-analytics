from pathlib import Path
import pandas as pd

RAW = Path("data/raw")

for f in sorted(RAW.glob("*.csv")):
    df = pd.read_csv(f)
    print("=" * 60)
    print(f.name, "| rows:", len(df), "| cols:", df.shape[1])
    print("duplicate rows:", int(df.duplicated().sum()))
    nulls = df.isna().sum()
    nulls = nulls[nulls > 0]
    print("columns with missing values:")
    print(nulls.to_string() if len(nulls) else "  none")
    print("columns:", list(df.columns))