import os

# Lista global para almacenar gastos
expenses = []
monthly_budget = 0.0

def add_expense():
    print("\n--- ADD EXPENSE ---")
    date = input("Enter date (YYYY-MM-DD): ")
    category = input("Enter category (e.g., food, transport): ")
    
    try:
        amount = float(input("Enter amount: $"))
    except ValueError:
        print("Invalid amount. Please enter a number.")
        return

    description = input("Enter description: ")

    expense = {
        "date": date,
        "category": category,
        "amount": amount,
        "description": description
    }

    expenses.append(expense)
    print("Expense added successfully.")

def view_expenses():
    print("\n--- EXPENSE LIST ---")
    if not expenses:
        print("No expenses recorded yet.")
        return
    for i, expense in enumerate(expenses, start=1):
        print(f"{i}. {expense['date']} | ${expense['amount']:.2f} | {expense['category']} | {expense['description']}")

def set_monthly_budget():
    global monthly_budget
    print("\n--- SET MONTHLY BUDGET ---")
    try:
        monthly_budget = float(input("Enter your monthly budget: $"))
        print(f"Monthly budget set to: ${monthly_budget:.2f}")
    except ValueError:
        print("Invalid input. Please enter a number.")

def view_summary():
    print("\n--- BUDGET SUMMARY ---")
    total_spent = sum(expense['amount'] for expense in expenses)
    print(f"Total spent: ${total_spent:.2f}")
    print(f"Monthly budget: ${monthly_budget:.2f}")
    remaining = monthly_budget - total_spent
    print(f"Remaining balance: ${remaining:.2f}")
    if remaining < 0:
        print("Warning: You have exceeded your monthly budget.")

def save_expenses_to_file():
    print("\n--- SAVE EXPENSES ---")
    filename = input("Enter filename to save (e.g., expenses.txt): ")
    try:
        with open(filename, 'w') as f:
            for expense in expenses:
                line = f"{expense['date']},{expense['category']},{expense['amount']},{expense['description']}\n"
                f.write(line)
        print("Expenses saved successfully.")
    except:
        print("An error occurred while saving the file.")

def load_expenses_from_file():
    print("\n--- LOAD EXPENSES ---")
    filename = input("Enter filename to load (e.g., expenses.txt): ")
    if not os.path.exists(filename):
        print("File not found.")
        return
    try:
        with open(filename, 'r') as f:
            for line in f:
                parts = line.strip().split(',')
                if len(parts) == 4:
                    date = parts[0]
                    category = parts[1]
                    amount = float(parts[2])
                    description = parts[3]
                    expense = {
                        "date": date,
                        "category": category,
                        "amount": amount,
                        "description": description
                    }
                    expenses.append(expense)
        print("Expenses loaded successfully.")
    except:
        print("An error occurred while loading the file.")

def show_menu():
    print("\n--- PERSONAL EXPENSES MENU ---")
    print("1. Add expense")
    print("2. View all expenses")
    print("3. Set monthly budget")
    print("4. View summary")
    print("5. Save expenses to file")
    print("6. Load expenses from file")
    print("7. Exit")

# Main loop
while True:
    show_menu()
    choice = input("Select an option (1-7): ")

    if choice == "1":
        add_expense()
    elif choice == "2":
        view_expenses()
    elif choice == "3":
        set_monthly_budget()
    elif choice == "4":
        view_summary()
    elif choice == "5":
        save_expenses_to_file()
    elif choice == "6":
        load_expenses_from_file()
    elif choice == "7":
        print("Goodbye!")
        break
    else:
        print("Invalid option. Please select a number between 1 and 7.")
