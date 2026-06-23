import pandas as pd
import sqlite3
from pathlib import Path

RAW = Path("data/raw")
DB = "database/shealth.db"

print("RAW exists:", RAW.exists())

conn = sqlite3.connect(DB)

for f in sorted(RAW.glob("*.csv")):

    print("\n----------------------")
    print("Importing:", f.name)

    try:

        df = pd.read_csv(
            f,
            skiprows=1,
            engine="python",
            index_col=False
        )

        table_name = f.stem.split(".2026")[0]

        table_name = table_name.replace(".", "_")

        print("Table:", table_name)

        print("Rows:", len(df))

        df.to_sql(
            table_name,
            conn,
            if_exists="replace",
            index=False
        )

        print("Imported")

    except Exception as e:

        print("Failed")

        print(e)

conn.close()

print("\nDone.")