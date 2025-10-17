import tkinter as tk                # Import the tkinter module for creating GUI applications
from tkinter import ttk, messagebox, simpledialog, filedialog  # Import specific classes and functions from tkinter
import json                         # Import json module to handle saving and loading data in JSON format
from datetime import datetime        # Import datetime to get the current date and time
from datetime import datetime as dt  # Import datetime as dt for date conversion

class ExpenseTrackerApp:
    def __init__(self, root):
        # Constructor method to initialize the main window
        self.root = root
        self.root.title("Expense Tracker & Budget Planner")  # Set the title of the main window
        self.root.geometry("1100x500")  # Set the size of the main window

        self.expenses = []  # Initialize an empty list to store expenses
        self.categories = ["Stationary", "Food", "Subscriptions", "Clothing", "Transportation"]  # Predefined list of expense categories
        
        self.monthly_budget = self.get_initial_budget()  # Call method to get the initial monthly budget from the user
        
        self.create_widgets()  # Call method to create and place GUI components

    def get_initial_budget(self):
        # Method to get the initial budget from the user
        while True:
            # Show a dialog to ask for the monthly budget
            budget = simpledialog.askfloat("Monthly Budget", "Enter your monthly budget:", minvalue=0.01)
            if budget is not None:
                return budget  # Return the budget if the user entered a valid number
            else:
                # If the user did not enter a budget, ask if they want to exit the application
                if messagebox.askyesno("No Budget", "You haven't entered a budget. Do you want to exit?"):
                    self.root.quit()  # Close the application
                    return 0  # Return 0 as the budget (although the application will be closed)

    def create_widgets(self):
        # Method to create and place all GUI components

        # Main Frame to hold all other frames and widgets
        main_frame = ttk.Frame(self.root, padding="10")  # Create a frame with padding around its edges
        main_frame.grid(row=0, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))  # Place the frame in the grid layout

        # Frame for inputting new expenses
        input_frame = ttk.LabelFrame(main_frame, text="Add Expense", padding="10")  # Create a labeled frame for expense input
        input_frame.grid(row=0, column=0, sticky=(tk.W, tk.E, tk.N, tk.S), padx=5, pady=5)  # Place the frame in the grid layout

        # Label and Entry for entering the date of the expense
        ttk.Label(input_frame, text="Date (DD-MM-YYYY):").grid(row=0, column=0, sticky=tk.W)  # Label for date input
        self.date_entry = ttk.Entry(input_frame)  # Entry widget for user to input the date
        self.date_entry.grid(row=0, column=1, padx=5, pady=2)  # Place the entry widget in the grid layout

        # Label and Combobox for selecting the expense category
        ttk.Label(input_frame, text="Category:").grid(row=1, column=0, sticky=tk.W)  # Label for category selection
        self.category_combobox = ttk.Combobox(input_frame, values=self.categories)  # Combobox for selecting from predefined categories
        self.category_combobox.grid(row=1, column=1, padx=5, pady=2)  # Place the combobox in the grid layout

        # Label and Entry for entering the amount of the expense
        ttk.Label(input_frame, text="Amount:").grid(row=2, column=0, sticky=tk.W)  # Label for amount input
        self.amount_entry = ttk.Entry(input_frame)  # Entry widget for user to input the amount
        self.amount_entry.grid(row=2, column=1, padx=5, pady=2)  # Place the entry widget in the grid layout

        # Button to add the expense
        ttk.Button(input_frame, text="Add Expense", command=self.add_expense).grid(row=3, column=0, columnspan=2, pady=5)  # Button to trigger adding an expense

        # Frame for managing expense categories
        category_frame = ttk.LabelFrame(main_frame, text="Manage Categories", padding="10")  # Create a labeled frame for category management
        category_frame.grid(row=1, column=0, sticky=(tk.W, tk.E, tk.N, tk.S), padx=5, pady=5)  # Place the frame in the grid layout

        # Entry and Button for adding new categories
        self.new_category_entry = ttk.Entry(category_frame)  # Entry widget for new category input
        self.new_category_entry.grid(row=0, column=0, padx=5, pady=2)  # Place the entry widget in the grid layout
        ttk.Button(category_frame, text="Add Category", command=self.add_category).grid(row=0, column=1, padx=5, pady=2)  # Button to trigger adding a new category

        # Frame for displaying expenses and budget information
        display_frame = ttk.LabelFrame(main_frame, text="Expenses and Budget", padding="10")  # Create a labeled frame for displaying data
        display_frame.grid(row=0, column=1, rowspan=2, sticky=(tk.W, tk.E, tk.N, tk.S), padx=5, pady=5)  # Place the frame in the grid layout

        # Treeview for displaying a list of expenses
        self.expense_tree = ttk.Treeview(display_frame, columns=('Date', 'Category', 'Amount'), show='headings')  # Create a treeview to display expense data
        self.expense_tree.heading('Date', text='Date')  # Set the heading for the 'Date' column
        self.expense_tree.heading('Category', text='Category')  # Set the heading for the 'Category' column
        self.expense_tree.heading('Amount', text='Amount')  # Set the heading for the 'Amount' column
        self.expense_tree.grid(row=0, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))  # Place the treeview in the grid layout

        # Scrollbar for the treeview
        scrollbar = ttk.Scrollbar(display_frame, orient=tk.VERTICAL, command=self.expense_tree.yview)  # Create a vertical scrollbar for the treeview
        scrollbar.grid(row=0, column=1, sticky=(tk.N, tk.S))  # Place the scrollbar in the grid layout
        self.expense_tree.configure(yscrollcommand=scrollbar.set)  # Configure the treeview to use the scrollbar

        # Labels for displaying budget information
        self.budget_label = ttk.Label(display_frame, text=f"Monthly Budget: ₹{self.monthly_budget:.2f}")  # Label to display the monthly budget in rupees
        self.budget_label.grid(row=1, column=0, sticky=tk.W, pady=2)  # Place the label in the grid layout

        self.total_expenses_label = ttk.Label(display_frame, text="Total Expenses: ₹0.00")  # Label to display the total expenses in rupees
        self.total_expenses_label.grid(row=2, column=0, sticky=tk.W, pady=2)  # Place the label in the grid layout

        self.remaining_budget_label = ttk.Label(display_frame, text=f"Remaining Budget: ₹{self.monthly_budget:.2f}")  # Label to display the remaining budget in rupees
        self.remaining_budget_label.grid(row=3, column=0, sticky=tk.W, pady=2)  # Place the label in the grid layout

        # Button to save the data to a file
        ttk.Button(display_frame, text="Save Data", command=self.save_data).grid(row=4, column=0, pady=10)  # Button to trigger saving the data

        # Configure grid to expand and fill available space
        self.root.columnconfigure(0, weight=1)  # Configure the root window to expand horizontally
        self.root.rowconfigure(0, weight=1)  # Configure the root window to expand vertically
        main_frame.columnconfigure(1, weight=1)  # Configure the main frame to expand horizontally
        main_frame.rowconfigure(0, weight=1)  # Configure the main frame to expand vertically
        display_frame.columnconfigure(0, weight=1)  # Configure the display frame to expand horizontally
        display_frame.rowconfigure(0, weight=1)  # Configure the display frame to expand vertically

    def add_expense(self):
        # Method to add a new expense to the list
        try:
            # Get the input values from the GUI
            date_str = self.date_entry.get()
            category = self.category_combobox.get()
            amount = float(self.amount_entry.get())  # Convert the amount to a float
            
            # Convert date from DD-MM-YYYY to YYYY-MM-DD
            date = dt.strptime(date_str, "%d-%m-%Y").strftime("%Y-%m-%d")  # Parse and format the date
            
            # Check if all fields are filled
            if category and amount > 0:
                self.expenses.append({'date': date, 'category': category, 'amount': amount})  # Add the expense to the list
                self.update_expense_list()  # Update the display with the new expense
                self.update_budget_info()  # Update the budget information
                self.clear_input_fields()  # Clear input fields after adding the expense
            else:
                messagebox.showwarning("Invalid Input", "Please enter valid values for all fields.")  # Show a warning if inputs are invalid
        except ValueError:
            messagebox.showwarning("Invalid Amount", "Please enter a valid number for the amount.")  # Show a warning if the amount is invalid

    def add_category(self):
        # Method to add a new category to the list of categories
        new_category = self.new_category_entry.get()  # Get the new category from the entry field
        if new_category:
            if new_category not in self.categories:
                self.categories.append(new_category)  # Add the new category to the list
                self.category_combobox['values'] = self.categories  # Update the combobox with the new list of categories
                self.new_category_entry.delete(0, tk.END)  # Clear the input field
            else:
                messagebox.showwarning("Duplicate Category", "Category already exists.")  # Show a warning if the category already exists
        else:
            messagebox.showwarning("No Category", "Please enter a category.")  # Show a warning if no category is entered

    def update_expense_list(self):
        # Method to update the treeview with the current list of expenses
        for item in self.expense_tree.get_children():
            self.expense_tree.delete(item)  # Clear existing items in the treeview
        
        # Add each expense to the treeview
        for expense in self.expenses:
            self.expense_tree.insert('', 'end', values=(expense['date'], expense['category'], f"₹{expense['amount']:.2f}"))

    def update_budget_info(self):
        # Method to update budget information labels
        total_expenses = sum(expense['amount'] for expense in self.expenses)  # Calculate the total expenses
        remaining_budget = self.monthly_budget - total_expenses  # Calculate the remaining budget
        
        # Update the labels with the current budget and expenses information
        self.total_expenses_label.config(text=f"Total Expenses: ₹{total_expenses:.2f}")
        self.remaining_budget_label.config(text=f"Remaining Budget: ₹{remaining_budget:.2f}")

    def clear_input_fields(self):
        # Method to clear the input fields after adding an expense
        self.date_entry.delete(0, tk.END)  # Clear the date entry field
        self.category_combobox.set('')  # Reset the category combobox
        self.amount_entry.delete(0, tk.END)  # Clear the amount entry field

    def save_data(self):
        # Method to save the expense data to a JSON file
        file_path = filedialog.asksaveasfilename(defaultextension=".json", filetypes=[("JSON files", "*.json")])  # Open a file dialog to choose where to save the data
        if file_path:
            with open(file_path, 'w') as file:
                json.dump({
                    'monthly_budget': self.monthly_budget,
                    'expenses': self.expenses
                }, file, indent=4)  # Save the data as JSON with an indentation of 4 spaces
            messagebox.showinfo("Saved", "Data saved successfully.")  # Show a message indicating successful save

if __name__ == "__main__":
    root = tk.Tk()  # Create the main window
    app = ExpenseTrackerApp(root)  # Create an instance of the ExpenseTrackerApp class
    root.mainloop()  # Start the GUI event loop
