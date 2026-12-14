def read_expenses(filename):
    rows = []
    with open(filename) as file:
        header = file.readline()
        for line in file:
               columns = line.strip().split(",")
               clean = []
               for column in columns:
                    clean.append(column.strip())
               rows.append(clean)
    return rows
expenses = read_expenses("expenses.csv")
for row in expenses:
    print(row)