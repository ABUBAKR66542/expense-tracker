
# Expense Tracker

A command-line expense tracking application built with Python.

## Features

- Add, edit, and delete expenses
- Search expenses by description or category
- Calculate total expenses
- Display category-based statistics
- Save and load expense records using JSON
- Validate user input
- Display formatted tables using Rich

## Technologies

- Python 3.14
- Object-Oriented Programming
- JSON
- Rich
- unittest
- Git and GitHub

## Project Structure

- main.py - Command-line interface
- tracker.py - Expense management logic
- storage.py - JSON data storage
- test_tracker.py - Automated tests
- requirements.txt - Project dependencies

## Installation

Create a virtual environment and install the dependencies:

```bash
python -m venv .venv
pip install -r requirements.txt
```

Activate the virtual environment before installing dependencies.

## Run the Application

```bash
python main.py
```

## Run Tests

```bash
python -m unittest discover -s . -p "test_*.py" -v
```

The project includes 11 automated tests covering
expense management, input validation, data persistence,
and error handling.

## Author

Abubakr Nabil

## Project Status

Completed as a Python learning project.
