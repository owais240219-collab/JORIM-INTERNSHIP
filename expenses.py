import json
from datetime import date
from pathlib import Path

FILE = Path("expenses.json")


def load():
    if FILE.exists():
        return json.loads(FILE.read_text())
    return []


def save(expenses):
    FILE.write_text(json.dumps(expenses, indent=2))


def add_expense(expenses):
    try:
        amount = float(input("Amount: "))
    except ValueError:
        print("Please enter a number.")
        return
    if amount <= 0:
        print("Amount must be positive.")
        return
    category = input("Category: ").strip()
    expense = {"amount": amount, "category": category, "date": str(date.today())}
    expenses.append(expense)
    save(expenses)
    print("Saved!")


def show_all(expenses):
    if not expenses:
        print("No expenses yet.")
        return
    for e in expenses:
        print(e["date"], "|", e["category"], "|", e["amount"])


def show_total(expenses):
    total = sum(e["amount"] for e in expenses)
    print("Total:", total)


def main():
    expenses = load()
    while True:
        choice = input("\n1.Add 2.Show 3.Total 4.Exit: ")
        if choice == "1":
            add_expense(expenses)
        elif choice == "2":
            show_all(expenses)
        elif choice == "3":
            show_total(expenses)
        elif choice == "4":
            break
        else:
            print("Invalid choice")


main()