import subprocess
import sys
from pathlib import Path

PY = sys.executable

print("1/2 loading raw CSV files")
subprocess.run([PY, "src/load_raw.py"], check=True)

print("2/2 running SQL files in order")
sql_files = sorted(str(p) for p in Path("sql").glob("*.sql"))
subprocess.run([PY, "src/run_sql.py", *sql_files], check=True)

print("done")