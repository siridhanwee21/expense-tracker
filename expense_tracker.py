
import csv
from datetime import datetime

# Store expenses in a list
expenses = []


def add_expense():
    date = input("Enter date (YYYY-MM-DD): ")

    # Check date
    try:
        datetime.strptime(date, "%Y-%m-%d")
    except ValueError:
        print("Invalid date!")
        return

    category = input("Enter category: ")

    # Check amount
    try:
        amount = float(input("Enter amount: "))
        if amount <= 0:
            print("Amount must be greater than zero!")
            return
    except ValueError:
        print("Invalid amount!")
        return

    # Store as dictionary
    expense = {
        "date": date,
        "category": category,
        "amount": amount
    }

    expenses.append(expense)
    print("Expense added successfully!")


def show_totals():
    totals = {}

    for expense in expenses:
        category = expense["category"]
        amount = expense["amount"]

        if category in totals:
            totals[category] += amount
        else:
            totals[category] = amount

    print("\n--- Category Totals ---")
    for category, total in totals.items():
        print(category, ":", total)


def save_csv():
    with open("expenses.csv", "w", newline="") as file:
        writer = csv.DictWriter(
            file,
            fieldnames=["date", "category", "amount"]
        )

        writer.writeheader()
        writer.writerows(expenses)

    print("Expenses saved to expenses.csv!")


# Main program
while True:
    print("\n--- Expense Tracker ---")
    print("1. Add Expense")
    print("2. Show Category Totals")
    print("3. Save to CSV")
    print("4. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        add_expense()
    elif choice == "2":
        show_totals()
    elif choice == "3":
        save_csv()
    elif choice == "4":
        save_csv()
        print("Goodbye!")
        break
    else:
        print("Invalid choice!")
