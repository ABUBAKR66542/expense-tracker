
from decimal import InvalidOperation

from rich.console import Console
from rich.table import Table
from rich.text import Text

from tracker import ExpenseTracker


console = Console()


def show_expenses(entries):

    if not entries:
        print("No expenses found")
        return

    table = Table(title="Expense Tracker")

    table.add_column("ID", style="cyan")
    table.add_column("Date", style="cyan")
    table.add_column("Description")
    table.add_column("Category", style="yellow")
    table.add_column("Amount", style="green")

    for number, expense in entries:

        table.add_row(
            str(number),
            expense["date"],
            Text(expense["title"]),
            Text(expense["category"]),
            expense["amount"]
        )

    console.print(table)


def show_statistics(tracker):

    totals = tracker.get_category_totals()
    total = tracker.get_total()

    if not totals:
        print("No expenses found")
        return

    table = Table(title="Expense Statistics")

    table.add_column("Category", style="cyan")
    table.add_column("Amount", style="green")
    table.add_column("Percentage", style="yellow")

    for category, amount in totals.items():

        percentage = amount / total * 100

        table.add_row(
            Text(category),
            f"{amount:.2f} TRY",
            f"{percentage:.2f}%"
        )

    console.print(table)


def read_expense():

    title = input("Enter description: ")
    category = input("Enter category: ")
    amount = input("Enter amount: ")

    return title, category, amount


def main():

    try:
        tracker = ExpenseTracker()

    except (OSError, ValueError) as error:
        print(f"Could not load expenses: {error}")
        return

    while True:

        print("\n===== Expense Tracker V3 =====")
        print("1. Add Expense")
        print("2. Show All Expenses")
        print("3. Show Total")
        print("4. Search Expenses")
        print("5. Edit Expense")
        print("6. Delete Expense")
        print("7. Show Statistics")
        print("8. Exit")

        choice = input("Choose an option: ").strip()

        try:

            if choice == "1":
                tracker.add_expense(*read_expense())
                print("Expense added successfully!")

            elif choice == "2":
                show_expenses(
                    list(enumerate(tracker.expenses, start=1))
                )

            elif choice == "3":
                print(f"Total: {tracker.get_total():.2f} TRY")

            elif choice == "4":
                query = input("Enter search text: ")
                show_expenses(tracker.search_expenses(query))

            elif choice == "5":
                number = int(input("Enter expense ID: "))

                tracker.edit_expense(
                    number,
                    *read_expense()
                )

                print("Expense updated successfully!")

            elif choice == "6":
                number = int(input("Enter expense ID: "))

                confirm = input("Delete expense? (y/n): ")

                if confirm.strip().lower() == "y":
                    tracker.delete_expense(number)
                    print("Expense deleted successfully!")

            elif choice == "7":
                show_statistics(tracker)

            elif choice == "8":
                print("Goodbye!")
                break

            else:
                print("Invalid option")

        except (ValueError, InvalidOperation) as error:
            print(f"Invalid input: {error}")

        except OSError as error:
            print(f"File error: {error}")


if __name__ == "__main__":
    main()
