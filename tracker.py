
from datetime import date
from decimal import Decimal

from storage import load_expenses, save_expenses


class ExpenseTracker:

    def __init__(self):
        self.expenses = load_expenses()

    def _build_expense(self, title, category, amount_text, expense_date):

        title = title.strip()
        category = category.strip()

        if not title or not category:
            raise ValueError("Title and category are required")

        amount = Decimal(amount_text.strip())

        if not amount.is_finite() or amount <= 0:
            raise ValueError("Amount must be positive")

        if amount != amount.quantize(Decimal("0.01")):
            raise ValueError("Use up to two decimal places")

        return {
            "title": title,
            "category": category,
            "amount": f"{amount:.2f}",
            "date": expense_date
        }

    def _save(self, updated_expenses):
        save_expenses(updated_expenses)
        self.expenses = updated_expenses

    def _get_index(self, number):

        if not 1 <= number <= len(self.expenses):
            raise ValueError("Expense not found")

        return number - 1

    def add_expense(self, title, category, amount_text):

        expense = self._build_expense(
            title,
            category,
            amount_text,
            date.today().isoformat()
        )

        self._save(self.expenses + [expense])

    def search_expenses(self, query):

        query = query.strip().casefold()
        results = []

        for number, expense in enumerate(self.expenses, start=1):

            if query in expense["title"].casefold() or \
               query in expense["category"].casefold():

                results.append((number, expense))

        return results

    def edit_expense(self, number, title, category, amount_text):

        index = self._get_index(number)

        updated_expenses = self.expenses.copy()

        updated_expenses[index] = self._build_expense(
            title,
            category,
            amount_text,
            self.expenses[index]["date"]
        )

        self._save(updated_expenses)

    def delete_expense(self, number):

        index = self._get_index(number)

        updated_expenses = self.expenses.copy()
        updated_expenses.pop(index)

        self._save(updated_expenses)

    def get_total(self):

        total = Decimal("0.00")

        for expense in self.expenses:
            total += Decimal(expense["amount"])

        return total

    def get_category_totals(self):

        totals = {}

        for expense in self.expenses:

            category = expense["category"].strip().casefold()
            amount = Decimal(expense["amount"])

            totals[category] = totals.get(
                category, Decimal("0.00")
            ) + amount

        return totals
