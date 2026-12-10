def total_expenses(amounts):
    total = 0
    for amount in amounts:
        total = total + amount
    return total

expenses = [12.50, 8.75, 20.00, 4.25]
total = total_expenses(expenses)
print("Total:", total)