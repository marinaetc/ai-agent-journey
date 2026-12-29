import json
import os
import requests
import pandas as pd
import sqlite3

input_file = "messy_expenses.csv"

try:
    df = pd.read_csv(input_file)
except FileNotFoundError:
    raise SystemExit(f"Error: file not found: {input_file}")
except Exception as e:
    raise SystemExit(f"Error: could not read {input_file}: {e}")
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
totals = dict(cur.fetchall())
print(totals)

conn.close()

api_key = os.environ.get("GEMINI_API_KEY")

prompt = f"Here are expense totals by category in Canadian dollars: {totals}. Write a plain-English summary in exactly 5 short lines. Mention the largest category and the total spent overall."

url = f"https://generativelanguage.googleapis.com/v1beta/models/gemini-3.5-flash-lite:generateContent?key={api_key}"
body = {"contents": [{"parts": [{"text": prompt}]}]}
response = requests.post(url, json=body, timeout=30)

print("Status code:", response.status_code)
result = response.json()
 
summary = result["candidates"][0]["content"]["parts"][0]["text"]
print(summary)

report = {"totals": totals, "summary": summary}

with open("report.json", "w") as file:
    json.dump(report, file, indent=2)

with open("report.md", "w") as file:
    file.write("# Expense Report\n\n")
    file.write(summary + "\n")

print("Saved report.json and report.md")