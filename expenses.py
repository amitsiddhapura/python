expenses = [10.5, 8, 5, 15, 20, 5, 3]

total=0

for expense in expenses:
    total = total + expense

total = sum(expenses)

print("total expense: $", total, sep = '')