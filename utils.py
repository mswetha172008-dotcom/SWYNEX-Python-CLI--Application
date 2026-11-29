import json
import os

DATA_FILE = "expenses.json"


def load_expenses():
    """Load expenses from the JSON file."""
    if not os.path.exists(DATA_FILE):
        return []
    try:
        with open(DATA_FILE, "r") as f:
            return json.load(f)
    except (json.JSONDecodeError, OSError):
        print("Could not read data file. Starting with an empty list.")
        return []


def save_expenses(expenses):
    """Save expenses to the JSON file."""
    try:
        with open(DATA_FILE, "w") as f:
            json.dump(expenses, f, indent=2)
    except OSError as e:
        print(f"Error saving data: {e}")


def get_valid_amount(prompt):
    """Keep asking until a positive number is entered."""
    while True:
        try:
            amount = float(input(prompt))
            if amount <= 0:
                print("Amount must be greater than 0.")
                continue
            return amount
        except ValueError:
            print("Invalid input. Please enter a number.")


def get_valid_text(prompt):
    """Keep asking until non-empty text is entered."""
    while True:
        text = input(prompt).strip()
        if text:
            return text
        print("This field cannot be empty.")
