
import unittest

from decimal import Decimal, InvalidOperation
from pathlib import Path
from tempfile import TemporaryDirectory
from unittest.mock import patch

from tracker import ExpenseTracker


class TestExpenseTracker(unittest.TestCase):

    def setUp(self):

        temp_dir = TemporaryDirectory()
        self.addCleanup(temp_dir.cleanup)

        self.file_path = Path(temp_dir.name) / "expenses.json"

        patcher = patch("storage.FILE_NAME", self.file_path)
        patcher.start()
        self.addCleanup(patcher.stop)

        self.tracker = ExpenseTracker()

    def test_add_expense(self):

        self.tracker.add_expense("Book", "Education", "100")

        self.assertEqual(len(self.tracker.expenses), 1)
        self.assertEqual(self.tracker.expenses[0]["title"], "Book")

    def test_total(self):

        self.tracker.add_expense("Book", "Education", "100")
        self.tracker.add_expense("Bus", "Transport", "20.50")

        self.assertEqual(
            self.tracker.get_total(),
            Decimal("120.50")
        )

    def test_search_expense(self):

        self.tracker.add_expense("Book", "Education", "100")

        results = self.tracker.search_expenses("BOOK")

        self.assertEqual(len(results), 1)

    def test_edit_expense(self):

        self.tracker.add_expense("Book", "Education", "100")

        self.tracker.edit_expense(
            1, "New Book", "Education", "150"
        )

        self.assertEqual(
            self.tracker.get_total(),
            Decimal("150.00")
        )

    def test_delete_expense(self):

        self.tracker.add_expense("Book", "Education", "100")
        self.tracker.delete_expense(1)

        self.assertEqual(len(self.tracker.expenses), 0)

    def test_category_totals(self):

        self.tracker.add_expense("Book", "Education", "100")
        self.tracker.add_expense("Pen", "education", "20")

        totals = self.tracker.get_category_totals()

        self.assertEqual(
            totals["education"],
            Decimal("120.00")
        )

    def test_invalid_amount(self):

        for amount in ["-10", "0", "hello", "1.234", "NaN"]:

            with self.subTest(amount=amount):

                with self.assertRaises(
                    (ValueError, InvalidOperation)
                ):
                    self.tracker.add_expense(
                        "Book", "Education", amount
                    )

        self.assertEqual(len(self.tracker.expenses), 0)

    def test_invalid_id(self):

        with self.assertRaises(ValueError):
            self.tracker.delete_expense(100)

    def test_persistence(self):

        self.tracker.add_expense("Book", "Education", "100")

        new_tracker = ExpenseTracker()

        self.assertEqual(len(new_tracker.expenses), 1)
        self.assertEqual(
            new_tracker.get_total(),
            Decimal("100.00")
        )

    def test_save_failure(self):

        with patch(
            "tracker.save_expenses",
            side_effect=OSError("Save failed")
        ):

            with self.assertRaises(OSError):
                self.tracker.add_expense(
                    "Book", "Education", "100"
                )

        self.assertEqual(len(self.tracker.expenses), 0)

    def test_invalid_json(self):

        self.file_path.write_text(
            "Invalid JSON",
            encoding="utf-8"
        )

        with self.assertRaises(ValueError):
            ExpenseTracker()


if __name__ == "__main__":
    unittest.main()
