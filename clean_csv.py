import pandas as pd

df = pd.read_csv("messy_expenses.csv")
print("Rows before cleaning:", len(df))

df["name"] = df["name"].str.strip()
df["category"] = df["category"].str.strip()
df["date"] = pd.to_datetime(df["date"], format="mixed").dt.strftime("%Y-%m-%d")   

df = df.drop_duplicates()

print("Rows after cleaning:", len(df))
print(df)

summary = df.groupby("category")["amount"].sum()
print(summary)

df.to_csv("clean_expenses.csv", index=False)
summary.to_csv("clean_summary.csv")
print("Saved clean_expenses.csv and clean_summary.csv")