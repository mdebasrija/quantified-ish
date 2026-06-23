import pandas as pd
import sqlite3

file = "data/raw/com.samsung.shealth.tracker.heart_rate.20260623131742.csv"

df = pd.read_csv(
    file,
    skiprows=1,
    engine="python",
    index_col=False
)

print(df.iloc[0])

conn = sqlite3.connect("database/test.db")

df.to_sql(
    "heart_rate",
    conn,
    if_exists="replace",
    index=False
)

conn.close()

print("done")