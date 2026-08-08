print("========== EXPENSE TRACKER ==========")

total = 0

while True:
    expense = input("Enter expense amount (or 'done' to finish): ")

    if expense.lower() == "done":
        break

    try:
        expense = float(expense)

        if expense < 0:
            print("Expense cannot be negative!")
        else:
            total = total + expense
            print(f"Expense added: {expense:.2f}")

    except ValueError:
        print("Please enter a valid amount!")

print("\n========== SUMMARY ==========")
print(f"Total Spent: {total:.2f}")
print("==============================")