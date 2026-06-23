import pandas as pd
import sqlite3
from pathlib import Path


from pathlib import Path

BASE = Path(__file__).resolve().parent.parent

RAW = BASE / "data" / "raw"
DB = BASE / "database" / "shealth.db"

print("BASE =", BASE)
print("RAW =", RAW)
print("RAW exists =", RAW.exists())

with open(next(RAW.glob("*heart_rate*.csv"))) as fh:
    for i, line in enumerate(fh):
        print(i, line[:120])
        if i > 3: break

conn = sqlite3.connect(DB)
print("RAW exists:", RAW.exists())

for f in RAW.glob("*.csv"):

    table = f.stem.split(".2026")[0]
    table = table.replace(".", "_")

    print(f"Importing {table}")

    try:

        df = pd.read_csv(
            f,
            skiprows=1,
            low_memory=False
        )

        df.to_sql(
            table,
            conn,
            if_exists="replace",
            index=False
        )

    except Exception as e:

        print(f)
        print(e)

conn.close()