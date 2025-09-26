from datetime import datetime  # Fixed Import Issue
import os

class Expense:
    def __init__(self, date, description, amount):
        self.date = date
        self.description = description
        self.amount = amount

    def __str__(self):
        return f"{self.date},{self.description},{self.amount}"

    @staticmethod
    def from_string(expense_str):
        parts = expense_str.strip().split('|')
        if len(parts) == 3:
            date, description, amount = parts
            return Expense(date, description, float(amount))
        return None  # Ignore invalid lines


class ExpenseTracker:
    FILE_NAME = os.path.join(os.path.dirname(__file__), "expenses.txt")

    def __init__(self):
        self.expenses = []
        self.ensure_file_exists()
        self.load_expenses()

    def ensure_file_exists(self):
        """Ensures the file exists by opening it in append mode."""
        file = open(self.FILE_NAME, "a")  # Create the file if it doesn't exist
        file.close()  # Immediately close it

    def load_expenses(self):
        """Loads expenses from the file."""
        self.ensure_file_exists()
        file = open(self.FILE_NAME, "r")  # Open in read mode
        lines = file.readlines()
        file.close()

        for line in lines:
            expense = Expense.from_string(line.strip())
            if expense:
                self.expenses.append(expense)

    def save_expenses(self):
        """Writes all expenses to the file."""
        file = open(self.FILE_NAME, "w")  # Open in write mode (overwrite)
        for expense in self.expenses:
            file.write(str(expense) + "\n")
        file.close()  # Close after writing

    def add_expense(self, expense):
        """Adds an expense and writes to the file."""
        self.expenses.append(expense)
        file = open(self.FILE_NAME, "a")  # Open in append mode
        file.write(str(expense) + "\n")  # Write new expense
        file.close()  # Close after writing
        print("Expense added successfully.")

    def remove_expense(self, index):
        """Removes an expense and updates the file."""
        if 0 <= index < len(self.expenses):
            del self.expenses[index]
            self.save_expenses()  # Save changes
            print("Expense removed successfully.")
        else:
            print("Invalid expense index.")

    def view_expenses(self):
        """Displays all expenses."""
        if len(self.expenses) == 0:
            print("No expenses found.")
        else:
            print("Expenses List:")
            for i, expense in enumerate(self.expenses, start=1):
                print(f"{i}. Date: {expense.date}, Description: {expense.description}, Amount: ${expense.amount:.2f}")

    def total_expense(self):
        """Calculates the total expense."""
        total = sum(expense.amount for expense in self.expenses)
        print(f"Total Expenses: ${total:.2f}")

    def clear_expenses_monthly(self):
        """Clears expenses at the start of a new month."""
        file = open(self.FILE_NAME, "r")  # Read last entry
        lines = file.readlines()
        file.close()

        if len(lines) > 0:
            last_entry = lines[-1].strip()  # Get last saved expense
            last_date = last_entry.split(',')[0]  # Extract date
            last_date_obj = datetime.strptime(last_date, "%Y-%m-%d")
            today = datetime.now()

            if today.month != last_date_obj.month:
                self.clear_all_expenses()
                print("New month detected! Expenses have been cleared.")

    def clear_all_expenses(self):
        """Completely clears the file and all expenses."""
        file = open(self.FILE_NAME, "w")  # Open file in write mode to erase
        file.write("")  # Clear file content
        file.close()  # Close the file
        self.expenses = []  # Clear list in memory
        print("All expenses have been cleared successfully!")


def main() -> None:
    tracker = ExpenseTracker()
    tracker.clear_expenses_monthly()  # Check for monthly reset

    while True:
        print("\nExpense Tracker Menu:")
        print("1. Add Expense")
        print("2. Remove Expense")
        print("3. View Expenses")
        print("4. Total Expenses")
        print("5. Clear All Expenses")
        print("6. EXIT")

        choice = input("Enter your choice (1-6): ")

        if choice == "1":
            date = input("Enter the date (YYYY-MM-DD): ")
            description = input("Enter the description: ")
            amount = float(input("Enter the amount: "))
            expense = Expense(date, description, amount)

            tracker.add_expense(expense)
        elif choice == "2":
            index = int(input("Enter the expense index to remove: ")) - 1
            tracker.remove_expense(index)
        elif choice == "3":
            tracker.view_expenses()
        elif choice == "4":
            tracker.total_expense()
        elif choice == "5":
            confirm = input("Are you sure you want to delete all expenses? (yes/no): ").lower()
            if confirm == "yes":
                tracker.clear_all_expenses()
            else:
                print("Clear action canceled.")
        elif choice == "6":
            print("Goodbye.")
            break
        else:
            print("INVALID CHOICE. PLEASE TRY AGAIN.")


if __name__ == "__main__":
    main()
