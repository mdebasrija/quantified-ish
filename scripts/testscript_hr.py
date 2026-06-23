import pandas as pd

df = pd.read_csv(
    "data/raw/com.samsung.shealth.tracker.heart_rate.20260623131742.csv",
    skiprows=1,
    engine="python"
)

print(df.columns.tolist())
print(df.iloc[0])