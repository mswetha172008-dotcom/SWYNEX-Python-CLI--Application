from utils import (load_expenses, save_expenses,
                   get_valid_amount, get_valid_text)


def add_expense(expenses):
    title = get_valid_text("Expense name: ")
    amount = get_valid_amount("Amount: ")
    expenses.append({"title": title, "amount": amount})
    save_expenses(expenses)
    print("Expense added.")


def view_expenses(expenses):
    if not expenses:
        print("No expenses yet.")
        return
    for i, e in enumerate(expenses, start=1):
        print(f"{i}. {e['title']} - Rs.{e['amount']:.2f}")


def total_expenses(expenses):
    total = sum(e["amount"] for e in expenses)
    print(f"Total spent: Rs.{total:.2f}")


def delete_expense(expenses):
    view_expenses(expenses)
    if not expenses:
        return
    try:
        number = int(input("Enter number to delete: "))
        removed = expenses.pop(number - 1)
        save_expenses(expenses)
        print(f"Deleted: {removed['title']}")
    except ValueError:
        print("Please enter a valid number.")
    except IndexError:
        print("No expense with that number.")


def main():
    expenses = load_expenses()
    while True:
        print("\n--- Expense Tracker ---")
        print("1. Add expense")
        print("2. View expenses")
        print("3. Show total")
        print("4. Delete expense")
        print("5. Exit")
        choice = input("Choose an option (1-5): ").strip()

        if choice == "1":
            add_expense(expenses)
        elif choice == "2":
            view_expenses(expenses)
        elif choice == "3":
            total_expenses(expenses)
        elif choice == "4":
            delete_expense(expenses)
        elif choice == "5":
            print("Goodbye!")
            break
        else:
            print("Invalid choice. Try again.")


if __name__ == "__main__":
    main()
