import pandas as pd
import sqlite3

df = pd.read_csv("messy_expenses.csv")
df["name"] = df["name"].str.strip()
df["category"] = df["category"].str.strip()
df["date"] = pd.to_datetime(df["date"], format="mixed").dt.strftime("%Y-%m-%d")
df = df.drop_duplicates()

print("Cleaned rows:", len(df))
print(df)

conn = sqlite3.connect("project0.db")
cur = conn.cursor()
cur.execute("DROP TABLE IF EXISTS expenses")
cur.execute("CREATE TABLE expenses (name TEXT, amount REAL, date TEXT, category TEXT)")

rows = df.values.tolist()
cur.executemany("INSERT INTO expenses VALUES (?,?,?,?)", rows)
conn.commit()

cur.execute("SELECT category, SUM(amount) FROM expenses GROUP BY category")
for row in cur.fetchall():
    print(row)

conn.close()