import csv
import json
from collections import defaultdict
from datetime import date
from pathlib import Path

FILE = Path("expenses.json")


class ExpenseTracker:
    def __init__(self, path=FILE):
        self.path = path
        self.expenses = self._load()

    def _load(self):
        if not self.path.exists():
            return []
        try:
            data = json.loads(self.path.read_text())
        except json.JSONDecodeError:
            print("Warning: expenses file is damaged. Starting empty.")
            return []
        # give old records (from the first version) an id
        next_id = max((e["id"] for e in data if "id" in e), default=0) + 1
        for e in data:
            if "id" not in e:
                e["id"] = next_id
                next_id += 1
            e.setdefault("note", "")
        return data

    def _save(self):
        self.path.write_text(json.dumps(self.expenses, indent=2))

    def add(self, amount, category, note="", when=None):
        new_id = max((e["id"] for e in self.expenses), default=0) + 1
        expense = {
            "id": new_id,
            "amount": amount,
            "category": category,
            "note": note,
            "date": when or str(date.today()),
        }
        self.expenses.append(expense)
        self._save()
        return expense

    def delete(self, expense_id):
        for e in self.expenses:
            if e["id"] == expense_id:
                self.expenses.remove(e)
                self._save()
                return True
        return False

    def by_category(self, category):
        return [e for e in self.expenses if e["category"].lower() == category.lower()]

    def total(self, items=None):
        items = self.expenses if items is None else items
        return sum(e["amount"] for e in items)

    def category_totals(self):
        totals = defaultdict(float)
        for e in self.expenses:
            totals[e["category"]] += e["amount"]
        return dict(sorted(totals.items(), key=lambda x: x[1], reverse=True))

    def monthly_totals(self):
        totals = defaultdict(float)
        for e in self.expenses:
            totals[e["date"][:7]] += e["amount"]   # "2026-12"
        return dict(sorted(totals.items()))

    def export_csv(self, filename="expenses_export.csv"):
        with open(filename, "w", newline="", encoding="utf-8") as f:
            writer = csv.DictWriter(f, fieldnames=["id", "date", "category", "amount", "note"])
            writer.writeheader()
            for e in sorted(self.expenses, key=lambda x: x["date"]):
                writer.writerow({k: e[k] for k in writer.fieldnames})
        return filename


# ---------- input helpers ----------
def ask_amount():
    while True:
        try:
            amount = float(input("Amount: "))
            if amount > 0:
                return amount
            print("Amount must be positive.")
        except ValueError:
            print("Please enter a number.")


def ask_date():
    while True:
        text = input("Date (YYYY-MM-DD, Enter for today): ").strip()
        if not text:
            return None
        try:
            return str(date.fromisoformat(text))
        except ValueError:
            print("Use the format YYYY-MM-DD.")


# ---------- display helpers ----------
def print_rows(items):
    if not items:
        print("No expenses found.")
        return
    for e in sorted(items, key=lambda x: x["date"]):
        print(f"{e['id']:>3} | {e['date']} | {e['category']:<12} | {e['amount']:>10.2f} | {e['note']}")


def main():
    tracker = ExpenseTracker()
    menu = (
        "\n1.Add  2.List  3.Search category  4.Delete  "
        "5.By category  6.By month  7.Export CSV  8.Exit: "
    )
    while True:
        choice = input(menu).strip()
        if choice == "1":
            amount = ask_amount()
            category = input("Category: ").strip().title() or "Other"
            note = input("Note (optional): ").strip()
            tracker.add(amount, category, note, ask_date())
            print("Saved!")
        elif choice == "2":
            print_rows(tracker.expenses)
            print("Total:", round(tracker.total(), 2))
        elif choice == "3":
            found = tracker.by_category(input("Category: ").strip())
            print_rows(found)
            print("Total:", round(tracker.total(found), 2))
        elif choice == "4":
            print_rows(tracker.expenses)
            try:
                expense_id = int(input("ID to delete: "))
            except ValueError:
                print("Please enter a number.")
                continue
            print("Deleted." if tracker.delete(expense_id) else "ID not found.")
        elif choice == "5":
            for cat, amount in tracker.category_totals().items():
                print(f"{cat:<12} {amount:>10.2f}")
        elif choice == "6":
            for month, amount in tracker.monthly_totals().items():
                print(f"{month}  {amount:>10.2f}")
        elif choice == "7":
            print("Exported to", tracker.export_csv())
        elif choice == "8":
            break
        else:
            print("Invalid choice")


if __name__ == "__main__":
    main()