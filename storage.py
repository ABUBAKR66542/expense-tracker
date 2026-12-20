
import json
from pathlib import Path
from decimal import Decimal, InvalidOperation


FILE_NAME = Path(__file__).with_name("expenses.json")


def load_expenses():

    try:
        with FILE_NAME.open("r", encoding="utf-8") as file:
            expenses = json.load(file)

    except FileNotFoundError:
        return []

    if not isinstance(expenses, list):
        raise ValueError("Invalid expenses file")

    for expense in expenses:
        if not isinstance(expense, dict):
            raise ValueError("Invalid expense record")

        for key in ("title", "category", "amount", "date"):
            if not isinstance(expense.get(key), str):
                raise ValueError("Invalid expense record")

        try:
            amount = Decimal(expense["amount"])

            if not amount.is_finite() or amount <= 0:
                raise ValueError("Invalid saved amount")

        except InvalidOperation:
            raise ValueError("Invalid saved amount")

    return expenses


def save_expenses(expenses):

    temp_file = FILE_NAME.with_suffix(".tmp")

    with temp_file.open("w", encoding="utf-8") as file:
        json.dump(
            expenses,
            file,
            indent=4,
            ensure_ascii=False
        )

    temp_file.replace(FILE_NAME)
