import pandas as pd

df = pd.read_csv("expenses_pandas.csv")
print(df)

print("Totals BEFORE cleaning:")
print(df.groupby("category")["amount"].sum())

df["category"] = df["category"].str.strip()
df["name"] = df["name"].str.strip()

summary = df.groupby("category")["amount"].sum()

print("Totals AFTER cleaning:")
print(summary)

summary.to_csv("summary.csv")
print("Saved to summary.csv")
