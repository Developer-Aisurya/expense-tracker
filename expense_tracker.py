"""Expense Tracker: a simple command-line expense tracker.

Add expenses with a category, view them, and see the total.
Data is saved in expenses.json so it is still there next time.
"""

import json

FILE_NAME = "expenses.json"


def save_expenses():
    with open(FILE_NAME, "w", encoding="utf-8") as f:
        json.dump(expenses, f)


def load_expenses():
    try:
        with open(FILE_NAME, "r", encoding="utf-8") as f:
            return json.load(f)
    except FileNotFoundError:
        return []


expenses = load_expenses()


def valid_expense_category():
    while True:
        category = input("Please enter the category: ").strip().capitalize()
        if category == "":
            print("Category should not be empty.")
        elif category.isdigit():
            print("Category can not contain numerics.")
        else:
            return category


def valid_expense_amount():
    while True:
        try:
            amount = float(input("Please enter the expense amount: "))
            if amount <= 0:
                print("Amount should be greater than 0.")
                continue
            return amount
        except ValueError:
            print("Amount should be a number.")


def add_expense():
    expense = {}
    expense["amount"] = valid_expense_amount()
    expense["category"] = valid_expense_category()
    expenses.append(expense)
    save_expenses()
    print("Expense added successfully.")


def show_expenses():
    if not expenses:
        print("No expenses yet.")
        return
    for item in expenses:
        print(item)


def total_expenses():
    total = 0
    for item in expenses:
        total = total + item["amount"]
    print(f"Total expenses: {total}")


MENU_TEXT = """
======== Welcome to Expense Tracker ========
1. Add expense
2. Show expenses
3. Total Expenses
4. Exit
"""

OPTIONS = {
    "1": add_expense,
    "2": show_expenses,
    "3": total_expenses,
}


def menu():
    while True:
        print(MENU_TEXT)
        user_choice = input("Please select an option: ").strip()
        if user_choice == "4":
            print("Exited")
            break
        if user_choice in OPTIONS:
            OPTIONS[user_choice]()
        else:
            print("Please enter a valid option!")


if __name__ == "__main__":
    menu()
