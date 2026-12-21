import sqlite3
import pandas as pd

df = pd.read_csv("expenses_pandas.csv")
df["category"] = df["category"].str.strip()
pandas_totals = df.groupby("category")["amount"].sum().to_dict()

conn = sqlite3.connect("expenses.db")
cur = conn.cursor()
cur.execute("SELECT category, SUM(amount) FROM expenses GROUP BY category")
sql_totals = dict(cur.fetchall())
conn.close()

print("pandas:", pandas_totals)
print("SQL:   ", sql_totals)

for category in pandas_totals:
    p = round(pandas_totals[category], 2)
    s = round(sql_totals.get(category, 0), 2)
    if p == s:
        print(category, "MATCH:", p)
    else:
        print(category, "DIFFER - pandas:", p, " SQL:", s)