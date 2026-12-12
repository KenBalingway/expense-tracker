# Expense Tracker - Installment 7
# Author: Ken Longanilla Balingway
# Cleans input, formats currency, saves and loads expenses.csv, and handles errors.


def print_banner():
    """Print the program title banner."""
    print("=" * 40)
    print(f"{'EXPENSE TRACKER':^40}")
    print(f"{'Track your spending wisely':^40}")
    print("=" * 40)


def print_menu():
    """Print the main menu options."""
    print("\nMAIN MENU")
    print("  1. Add an expense")
    print("  2. View all expenses")
    print("  3. Show total spent")
    print("  4. Exit")


def print_footer(name):
    """Print the goodbye message and program footer."""
    print(f"Goodbye, {name}!")
    print("-" * 40)
    print("Made by: Ken Longanilla Balingway | Installment 7")
    print("=" * 40)


def ask_number(prompt):
    """Ask until the user types a valid number and return it as a float."""
    while True:
        try:
            return float(input(prompt).strip())
        except ValueError:
            print("  Please enter a number, e.g. 4.50")


def load_expenses():
    """Load saved expenses from expenses.csv and return them as a list."""
    expenses = []
    try:
        with open("expenses.csv", "r") as file:
            for line in file:
                clean_line = line.strip()
                if clean_line == "":
                    continue
                parts = clean_line.split(",")
                expenses.append({
                    "item": parts[0],
                    "amount": float(parts[1]),
                    "category": parts[2],
                })
        print(f"Loaded {len(expenses)} saved expenses.")
    except FileNotFoundError:
        print("No saved expenses yet.")
    return expenses


def save_expenses(expenses):
    """Rewrite expenses.csv with all records currently in the expenses list."""
    with open("expenses.csv", "w") as file:
        for expense in expenses:
            file.write(f"{expense['item']},{expense['amount']},{expense['category']}\n")


def calculate_tax(subtotal, tax_percent):
    """Calculate and return the tax for the given subtotal and tax rate."""
    return subtotal * (tax_percent / 100)


def size_message(amount):
    """Return a message describing the size of an expense amount."""
    if amount > 200:
        return "Huge expense - are you sure?"
    elif amount > 100:
        return "Big expense."
    elif amount > 50:
        return "Moderate expense."
    else:
        return "Small expense."


def add_expense(expenses):
    """Ask for a cleaned expense, append it to the list, and save to file."""
    item = input("Item? ").strip().replace(",", "")
    amount = ask_number("Amount? ")
    category = input("Category? ").strip().lower()
    expenses.append({
        "item": item,
        "amount": amount,
        "category": category,
    })
    print(f"  {size_message(amount)}")
    save_expenses(expenses)


def show_expenses(expenses):
    """Print every stored expense in a numbered list."""
    if len(expenses) == 0:
        print("  No expenses yet.")
        return
    number = 1
    for expense in expenses:
        print(f"  {number}. {expense['item']} ({expense['category']}):\t${expense['amount']:.2f}")
        number += 1


def show_total(expenses, tax_percent, budget):
    """Calculate and print the expense count, totals, and budget verdict."""
    count = len(expenses)
    subtotal = 0
    for expense in expenses:
        subtotal += expense["amount"]

    tax = calculate_tax(subtotal, tax_percent)
    total = subtotal + tax
    left_budget = budget - total

    print(f"  Expenses:\t{count}")
    print(f"  Subtotal:\t${subtotal:.2f}")
    print(f"  Tax ({tax_percent}%):\t${tax:.2f}")
    print(f"  Grand total:\t${total:.2f}")

    if total > budget:
        print(f"  Over budget by ${total - budget:.2f}!")
    elif total > budget * 0.90:
        print(f"  Careful: only ${left_budget:.2f} left.")
    else:
        print(f"  Within budget. ${left_budget:.2f} left.")


def main():
    """Run the expense tracker with persistence and error handling."""
    print_banner()
    expenses = load_expenses()

    name = input("What's your name? ").strip().title()
    tax_percent = ask_number("Tax rate %? ")
    budget = ask_number("Your budget? ")
    print(f"Welcome, {name}!")

    choice = ""
    while choice != "4":
        print_menu()
        choice = input("Choose 1-4: ").strip()

        if choice == "1":
            add_expense(expenses)
        elif choice == "2":
            show_expenses(expenses)
        elif choice == "3":
            show_total(expenses, tax_percent, budget)
        elif choice == "4":
            print_footer(name)
        else:
            print("  Please choose 1, 2, 3 or 4.")


main()