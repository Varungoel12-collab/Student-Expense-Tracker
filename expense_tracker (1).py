"""
Student Expense Tracker
Computational Thinking and Programming (2026CSAE100) - Bennett University

Features
    F1  Add Expense
    F2  View Expenses
    F3  Calculate Total
    F4  Budget Check
    F5  Category Summary
    F6  Change Budget
    F7  Exit (saves data and closes the program)

Data structures
    Expense (class)        - one expense record
    list of Expense        - all expenses
    dict {category: total} - category-wise summary
    JSON file              - permanent storage between runs
"""

import json
import os
from datetime import date

DATA_FILE = "expenses.json"
CATEGORIES = ["Food", "Travel", "Study Materials", "Subscriptions", "Other"]


# --------------------------------------------------------------------------
# Class design (Activity 6)
# --------------------------------------------------------------------------
class Expense:
    """A single expense record."""

    def __init__(self, amount, category, description, when=None):
        self.amount = amount
        self.category = category
        self.description = description
        self.date = when or date.today().isoformat()

    def to_dict(self):
        return {
            "amount": self.amount,
            "category": self.category,
            "description": self.description,
            "date": self.date,
        }

    @classmethod
    def from_dict(cls, data):
        return cls(data["amount"], data["category"], data["description"], data["date"])


class ExpenseTracker:
    """Holds the budget and the list of expenses and does all calculations."""

    def __init__(self, budget=0.0):
        self.budget = budget
        self.expenses = []          # list of Expense objects

    # F1 ------------------------------------------------------------------
    def add_expense(self, amount, category, description):
        expense = Expense(amount, category, description)
        self.expenses.append(expense)
        return expense

    # F3 ------------------------------------------------------------------
    def total_spent(self):
        total = 0.0
        for e in self.expenses:
            total += e.amount
        return total

    # F4 ------------------------------------------------------------------
    def remaining_budget(self):
        return self.budget - self.total_spent()

    def budget_status(self):
        """Decision tree: returns (status, message)."""
        spent = self.total_spent()
        if self.budget <= 0:
            return "NO_BUDGET", "No budget has been set."
        used = spent / self.budget * 100
        if spent > self.budget:
            return "OVER", f"Over budget by Rs {spent - self.budget:.2f}."
        elif used >= 80:
            return "WARNING", f"Warning: {used:.0f}% of the budget is used."
        else:
            return "SAFE", f"Within budget. {used:.0f}% of the budget is used."

    # F5 ------------------------------------------------------------------
    def category_summary(self):
        summary = {}
        for e in self.expenses:
            summary[e.category] = summary.get(e.category, 0.0) + e.amount
        return summary

    def top_category(self):
        summary = self.category_summary()
        if not summary:
            return None
        top = max(summary, key=summary.get)
        return top, summary[top]

    # File handling -------------------------------------------------------
    def save(self, filename=DATA_FILE):
        data = {
            "budget": self.budget,
            "expenses": [e.to_dict() for e in self.expenses],
        }
        try:
            with open(filename, "w") as f:
                json.dump(data, f, indent=2)
        except OSError as err:
            print(f"Could not save data: {err}")

    def load(self, filename=DATA_FILE):
        if not os.path.exists(filename):
            return False
        try:
            with open(filename) as f:
                data = json.load(f)
            self.budget = float(data["budget"])
            self.expenses = [Expense.from_dict(d) for d in data["expenses"]]
            return True
        except (json.JSONDecodeError, KeyError, ValueError, OSError):
            print("Saved file is damaged. Starting with empty data.")
            self.budget = 0.0
            self.expenses = []
            return False


# --------------------------------------------------------------------------
# Input helpers with exception handling
# --------------------------------------------------------------------------
def read_amount(prompt):
    """Keep asking until the user enters a positive number."""
    while True:
        text = input(prompt).strip()
        if text == "":
            print("Error: input cannot be empty.")
            continue
        try:
            value = float(text)
        except ValueError:
            print("Error: please enter a number, for example 150 or 99.50.")
            continue
        if value <= 0:
            print("Error: amount must be greater than zero.")
            continue
        return value


def read_category():
    """Show the category menu and return the chosen category."""
    print("Choose a category:")
    for i, name in enumerate(CATEGORIES, start=1):
        print(f"  {i}. {name}")
    while True:
        choice = input("Enter category number: ").strip()
        if choice.isdigit() and 1 <= int(choice) <= len(CATEGORIES):
            return CATEGORIES[int(choice) - 1]
        print(f"Error: enter a number from 1 to {len(CATEGORIES)}.")


def read_description():
    text = input("Enter description: ").strip()
    return text if text else "No description"


# --------------------------------------------------------------------------
# Menu actions
# --------------------------------------------------------------------------
def add_expense_menu(tracker):
    amount = read_amount("Enter amount (Rs): ")
    category = read_category()
    description = read_description()
    tracker.add_expense(amount, category, description)
    tracker.save()
    print("Expense added successfully.")


def view_expenses_menu(tracker):
    if not tracker.expenses:
        print("No expenses recorded yet.")
        return
    print(f"{'No.':<4}{'Date':<12}{'Category':<17}{'Amount (Rs)':>12}  Description")
    print("-" * 62)
    for i, e in enumerate(tracker.expenses, start=1):
        print(f"{i:<4}{e.date:<12}{e.category:<17}{e.amount:>12.2f}  {e.description}")


def total_menu(tracker):
    print(f"Total spent so far: Rs {tracker.total_spent():.2f}")


def budget_check_menu(tracker):
    print(f"Monthly budget : Rs {tracker.budget:.2f}")
    print(f"Total spent    : Rs {tracker.total_spent():.2f}")
    print(f"Remaining      : Rs {tracker.remaining_budget():.2f}")
    status, message = tracker.budget_status()
    print(message)


def summary_menu(tracker):
    summary = tracker.category_summary()
    if not summary:
        print("No expenses recorded yet.")
        return
    total = tracker.total_spent()
    print(f"{'Category':<17}{'Amount (Rs)':>12}{'Share':>8}")
    print("-" * 37)
    for category, amount in sorted(summary.items(), key=lambda x: x[1], reverse=True):
        print(f"{category:<17}{amount:>12.2f}{amount / total * 100:>7.1f}%")
    name, amount = tracker.top_category()
    print(f"Biggest spending category: {name} (Rs {amount:.2f})")


def change_budget_menu(tracker):
    tracker.budget = read_amount("Enter new monthly budget (Rs): ")
    tracker.save()
    print("Budget updated.")


def show_menu():
    print("\n===== STUDENT EXPENSE TRACKER =====")
    print("1. Add Expense")
    print("2. View Expenses")
    print("3. Calculate Total")
    print("4. Budget Check")
    print("5. Expense Summary")
    print("6. Change Budget")
    print("7. Exit")


def main():
    tracker = ExpenseTracker()
    if tracker.load():
        print(f"Loaded {len(tracker.expenses)} saved expense(s).")
    else:
        tracker.budget = read_amount("Enter your monthly budget (Rs): ")
        tracker.save()

    while True:
        show_menu()
        choice = input("Enter your choice (1-7): ").strip()
        if choice == "1":
            add_expense_menu(tracker)
        elif choice == "2":
            view_expenses_menu(tracker)
        elif choice == "3":
            total_menu(tracker)
        elif choice == "4":
            budget_check_menu(tracker)
        elif choice == "5":
            summary_menu(tracker)
        elif choice == "6":
            change_budget_menu(tracker)
        elif choice == "7":
            tracker.save()
            print("Data saved. Goodbye!")
            break
        else:
            print("Invalid choice. Please enter a number from 1 to 7.")


if __name__ == "__main__":
    main()
