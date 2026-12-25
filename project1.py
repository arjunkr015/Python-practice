import json
import os

FILENAME = "expenses.json"


def load_expenses():
    if os.path.exists(FILENAME):
        with open(FILENAME, "r") as f:
            return json.load(f)
    return []


def save_expenses(expenses):
    with open(FILENAME, "w") as f:
        json.dump(expenses, f, indent=2)


def add_expense(expenses):
    try:
        amount = float(input("Amount: ").strip())
    except ValueError:
        print("Invalid amount.")
        return
    category = input("Category: ").strip().lower()
    expenses.append({"amount": amount, "category": category})
    save_expenses(expenses)
    print(f"Added {amount} under {category}.")


def view_expenses(expenses):
    if not expenses:
        print("No expenses recorded.")
        return
    for i, e in enumerate(expenses, 1):
        print(f"{i}. {e['category']}: {e['amount']}")


def view_by_category(expenses):
    if not expenses:
        print("No expenses recorded.")
        return
    totals = {}
    for e in expenses:
        totals[e["category"]] = totals.get(e["category"], 0) + e["amount"]
    for cat, total in totals.items():
        print(f"{cat}: {total}")


def view_grand_total(expenses):
    total = sum(e["amount"] for e in expenses)
    print(f"Grand total: {total}")


def main():
    expenses = load_expenses()
    menu = """
1. Add expense
2. View all
3. View total by category
4. View grand total
5. Exit
"""
    while True:
        print(menu)
        choice = input("Choose: ").strip()
        if choice == "1":
            add_expense(expenses)
        elif choice == "2":
            view_expenses(expenses)
        elif choice == "3":
            view_by_category(expenses)
        elif choice == "4":
            view_grand_total(expenses)
        elif choice == "5":
            break
        else:
            print("Invalid choice.")


if __name__ == "__main__":
    main()