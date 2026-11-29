"""Unit tests for the Student Expense Tracker (run: python3 test_expense_tracker.py)."""

import os
import tempfile
import unittest

from expense_tracker import ExpenseTracker


class TestExpenseTracker(unittest.TestCase):
    def setUp(self):
        self.t = ExpenseTracker(budget=1000)

    def test_total_of_normal_expenses(self):
        self.t.add_expense(120, "Food", "Lunch")
        self.t.add_expense(40, "Travel", "Metro")
        self.assertEqual(self.t.total_spent(), 160)
        self.assertEqual(self.t.remaining_budget(), 840)

    def test_total_with_no_expenses(self):
        self.assertEqual(self.t.total_spent(), 0)

    def test_category_summary_groups_correctly(self):
        self.t.add_expense(100, "Food", "A")
        self.t.add_expense(50, "Food", "B")
        self.t.add_expense(30, "Travel", "C")
        self.assertEqual(self.t.category_summary(), {"Food": 150, "Travel": 30})
        self.assertEqual(self.t.top_category(), ("Food", 150))

    def test_top_category_when_empty(self):
        self.assertIsNone(self.t.top_category())

    def test_budget_status_safe_warning_over(self):
        self.t.add_expense(500, "Food", "x")
        self.assertEqual(self.t.budget_status()[0], "SAFE")
        self.t.add_expense(350, "Food", "y")
        self.assertEqual(self.t.budget_status()[0], "WARNING")
        self.t.add_expense(200, "Food", "z")
        self.assertEqual(self.t.budget_status()[0], "OVER")

    def test_budget_exactly_used_is_warning_not_over(self):
        self.t.add_expense(1000, "Other", "all of it")
        self.assertEqual(self.t.budget_status()[0], "WARNING")

    def test_save_and_load_round_trip(self):
        self.t.add_expense(99.5, "Study Materials", "Book")
        with tempfile.TemporaryDirectory() as folder:
            path = os.path.join(folder, "data.json")
            self.t.save(path)
            other = ExpenseTracker()
            self.assertTrue(other.load(path))
            self.assertEqual(other.budget, 1000)
            self.assertEqual(other.total_spent(), 99.5)
            self.assertEqual(other.expenses[0].description, "Book")

    def test_load_missing_file(self):
        self.assertFalse(ExpenseTracker().load("no_such_file.json"))

    def test_load_damaged_file(self):
        with tempfile.TemporaryDirectory() as folder:
            path = os.path.join(folder, "bad.json")
            with open(path, "w") as f:
                f.write("{ this is not json")
            t = ExpenseTracker(budget=500)
            self.assertFalse(t.load(path))
            self.assertEqual(t.expenses, [])


if __name__ == "__main__":
    unittest.main(verbosity=2)
