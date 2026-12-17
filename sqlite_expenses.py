import sqlite3

rows = [
    ("coffee", 4.25, "food"),
    ("groceries", 20.00, "food"),
    ("bus", 3.50, "transport"),
    ("taxi", 12.50, "transport"),
]

conn = sqlite3.connect("expenses.db")
cur = conn.cursor()
cur.execute("DROP TABLE IF EXISTS expenses")
cur.execute("CREATE TABLE expenses (name TEXT, amount REAL, category TEXT)")

cur.executemany("INSERT INTO expenses VALUES (?, ?, ?)", rows)
conn.commit()

cur.execute("SELECT category, SUM(amount) FROM expenses GROUP BY category")
for row in cur.fetchall():
    print(row)

conn.close()