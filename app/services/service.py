import traceback
import csv
from datetime import datetime

class expense_service:
     
     filename='expenses.csv'

     def add_expense(self,expenses):
      """Function to add a new expense record."""
      while True:
       try:
          # Ask for date
         date_str=input("The date of the expense in the format YYYY-MM-DD:\n")
         datetime.strptime(date_str, "%Y-%m-%d")
        # Ask for category
         category = input("Enter category (e.g., Food, Travel): \n").strip()
         if not category:
            raise ValueError("Category cannot be empty.")
         # Ask for amount
         amount_str = input("Enter amount: \n")
         amount = float(amount_str)
         if amount <= 0:
          raise ValueError("Amount must be positive.")
         # Ask for description
         description = input("Enter description: \n").strip()
         if not description:
          description = "No description provided"
         
         # If all validations pass, return dictionary
         expenses.append({
                "date": date_str,
                "category": category,
                "amount": amount,
                "description": description
            })
         print("Expense added successfully.")
         break;
       except ValueError as e:
            print(f"❌ Invalid input: {e}. Please try again.\n")     
          
     

# Function to load expenses from a file
     def load_expenses(self):
      """Function to load expenses from a file."""
      expenses = []
      try:
           with open(self.filename, 'r') as file:
            reader = csv.DictReader(file)
            for row in reader:
                # Check if all required keys exist before accessing them
                if all(key in row for key in ['Date', 'Category', 'Amount', 'Description']):
                    # Convert amount to float
                 if row['Amount']:
                    row['Amount'] = float(row['Amount'])
                    # Rename keys to match the format used in other functions
                    expense = {
                        'date': row['Date'],
                        'category': row['Category'],
                        'amount': row['Amount'],
                        'description': row['Description']
                    }
                    expenses.append(expense)
                else:
                    print(f"Skipping invalid expense record: {row}")
      except FileNotFoundError:
         print("No existing expenses found. Starting fresh.")
      return expenses
     
# Function to save expenses to a file
     def save_expenses(self,expenses):
       """Function to save expenses to a file."""
       with open(self.filename, 'w', newline='') as file:
         writer = csv.writer(file)
         writer.writerow(["Date", "Category", "Amount", "Description"])
         for expense in expenses:
            writer.writerow([expense['date'], expense['category'], expense['amount'], expense['description']])
         print("Expenses saved successfully.")
        
# Function to track expenses by category and check against the budget
     def track_budget(self,expenses, budget):
         """Function to track expenses and alert if budget is exceeded."""
         total_expenses = sum(expense['amount'] for expense in expenses)
         print(f"Total expenses: {total_expenses}")
         if total_expenses > budget:
            print("Warning: You have exceeded your budget!")
         else:
          print(f"You are within your budget. You have {budget - total_expenses} remaining.")

# Function to set and track a monthly budget
     def set_budget(self):
         """Function to set a monthly budget."""
         budget = float(input("Enter your monthly budget: "))
         return budget
     

# Function to view all expenses
     def view_expenses(self,expenses):
        """Function to display all expenses."""
        if not expenses:
             print("No expenses recorded.")
        else:
         for expense in expenses:
            if all(key in expense for key in ['date', 'category', 'amount', 'description']):
                 print(f"Date: {expense['date']}, Category: {expense['category']}, Amount: {expense['amount']}, Description: {expense['description']}")
            else:
                print(f"Invalid expense record: {expense}")
