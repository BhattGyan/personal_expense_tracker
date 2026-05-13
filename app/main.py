from services.service import expense_service

def main():
    serv=expense_service()
    print("Welcome to the Personal Expense Tracker")
    expenses = serv.load_expenses()
    budget = serv.set_budget()
    while True:
        print("1. Add Expense")
        print("2. View Expenses")
        print("3. Track Budget")
        print("4. Save Expenses")
        print("5. Exit")
        choice = input("Enter your choice: ")

        if choice == '1':
            serv.add_expense(expenses)
        elif choice == '2':
            serv.view_expenses(expenses)
        elif choice == '3':
            serv.track_budget(expenses, budget)
        elif choice == '4':
            serv.save_expenses(expenses)
        elif choice == '5':
            print("Exit successfully.")
            break
        else:
            print("Invalid choice, please select a valid option.")
# Start the program
main()