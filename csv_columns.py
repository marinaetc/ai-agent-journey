with open ("expenses.csv") as file:
    header = file.readline()
columns = header.strip().split(",")
print ("columns:")
for column in columns:
    print ("-", column)
    print ("-",column.strip())
print ("number of columns", len(columns)) 
