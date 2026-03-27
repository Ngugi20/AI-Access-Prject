import tkinter as tk
from tkinter import messagebox
from expenses import get_total

# Store data that will be kept across months for analysis
expenses = {}
monthly_data = {}

# Add expense which updates the current month's expenses and displays in listbox
def add_expense():    # FIXED: Now adds to current month data instead of resetting
    category = category_entry.get().strip()  # Get category input and remove extra spaces
    amount = amount_entry.get().strip()  # Get amount input and remove extra spaces

    if not category or not amount:  # Check if either of the field's is empty
        messagebox.showerror("Error", "Please fill all fields")  #give error message if any field is empty
        return  # Stop function execution if validation fails

    try:
        amount = float(amount) # Convert amount to float, if fails show error message
    except:
        messagebox.showerror("Error", "Enter a valid number") #give error message if amount is not a valid number
        return

    expenses[category] = expenses.get(category, 0) + amount # Add amount to existing category or create new entry if category doesn't exist

    expense_list.insert(tk.END, f"{category}: {amount}")  # Display the added expense in the listbox

    category_entry.delete(0, tk.END) # Clear input fields after adding expense in category
    amount_entry.delete(0, tk.END) # Clear input fields after adding amount of the expense


def save_month(): # Saves current month data and resets only inputs, not the entire expenses dictionary
    global expenses  # Use global to modify the expenses dictionary defined at the top

    month_name = month_entry.get().strip()   # Get month name input and remove extra spaces

    if not month_name:  # Check if month name is empty, if so show error message and stop execution
        messagebox.showerror("Error", "Please enter a month")
        return

    if not expenses:# Check if there are any expenses added for the month, if not show error message and stop execution
        messagebox.showerror("Error", "No expenses added")
        return
    
    print(monthly_data)  # Debugging line to check the current state of monthly_data before saving new month data, can be removed later

    try:
        budget = float(budget_entry.get()) # Try to convert budget input to float, if fails show error message
    except:
        messagebox.showerror("Error", "Enter a valid budget")
        return

    total = get_total(expenses)   # Calculate total expenses using the get_total function from expenses.py
    savings = budget - total      # Calculate savings by subtracting total expenses from budget

    monthly_data[month_name] = {     # Save the current month's data in monthly_data dictionary for later analysis
        "expenses": expenses.copy(),   # Use copy to save a snapshot of current expenses for the month, so that future changes to expenses won't affect this saved data
        "total": total,                # Save total expenses for the month
        "budget": budget,              # Save budget for the month
        "savings": savings             # Save savings for the month
    }

    # DISPLAY SAVED DATA IN LISTBOX
    expense_list.insert(tk.END, f"      {month_name}      ")  # Add month name as a header in the listbox for better organization
    for cat, amt in expenses.items():
        expense_list.insert(tk.END, f"{cat}: {amt}")
    expense_list.insert(tk.END, f"Total: {total}")
    expense_list.insert(tk.END, f"Budget: {budget}")
    expense_list.insert(tk.END, f"Savings: {savings}")
    expense_list.insert(tk.END, "Lets hit the next month!")

    #RESULT MESSAGE
    if savings > 0:  # If savings is positive, it means user saved money, otherwise they overspent
        msg = f"You saved {savings}"
    else:            # If savings is negative, it means user overspent, so we take absolute value to show how much they overspent
        msg = f"You overspent by {abs(savings)}"

    result_label.config(          # Display the result message in the result_label, showing month name, total expenses and whether user saved or overspent
        text=f"{month_name} recorded\nTotal: {total}\n{msg}"    # Display month name, total expenses and savings/overspending message in the result label
    )

    # Reset ONLY inputs (NOT list display)
    expenses.clear()
    budget_entry.delete(0, tk.END)
    month_entry.delete(0, tk.END)

# ANALYSIS FUNCTION
def analyze():     # Analyze the saved monthly data to find insights like highest spending month, top expense category, and savings info
    if not monthly_data:      # Check if there is any monthly data saved, if not show message and stop execution
        result_label.config(text="No data to analyze")     # Display message in result label
        return

    try:
        highest_month = max(   # Find the month with the highest total expenses by using max function with a key that looks up the total in monthly_data for each month
            monthly_data,      # The maximum(max) function will iterate through the keys of monthly_data (which are month names) and use the key function to get the total expenses for each month, and return the month with the highest total
            key=lambda m: monthly_data[m]["total"]  # The key function takes a month name (m) and returns the total expenses for that month from monthly_data, which is used by max to find the month with the highest total expenses
        )

        highest_total = monthly_data[highest_month]["total"]   # Get the total expenses for the highest spending month from monthly_data

        # Get expenses
        expenses_in_month = monthly_data[highest_month]["expenses"]  # Get the expenses dictionary for the highest spending month from monthly_data, which contains categories and their amounts

        if not expenses_in_month:  # Check if there are any expenses recorded for the highest spending month, if not show message and stop execution
            result_label.config(text="No expenses found for analysis")
            return

        # Top category
        top_category = max(expenses_in_month, key=expenses_in_month.get)   # Find the category with the highest amount in the expenses dictionary for the highest spending month by using max function with key as the get method of the expenses_in_month dictionary, which will return the amount for each category, and max will return the category with the highest amount
        top_value = expenses_in_month[top_category]    # Get the amount for the top category from the expenses_in_month dictionary using the top_category key

        # Savings info
        savings = monthly_data[highest_month]["savings"]   # Get the savings for the highest spending month from monthly_data, which will show how much was saved or overspent in that month
    except Exception as e:     # Catch any unexpected errors during analysis and show error message
        result_label.config(text="Error analyzing data")    # Display error message in result label if any exception occurs during analysis
        return

    # DISPLAY RESULTS CLEARLY
    result_label.config(
        text=f"ANALYSIS RESULT\n\n"
             f"Highest spending month: {highest_month}\n"
             f"Total spent: {highest_total}\n\n"
             f"Top expense: {top_category} ({top_value})\n\n"
             f"Savings: {savings}"
    )


# User Interface (UI) SETUP 
root = tk.Tk()   # Create the main application window using Tkinter, which will serve as the dashboard for the expense tracker.
root.title("Expense Dashboard")   # Set the title of the application window to "Expense Dashboard".
root.geometry("800x600") # Set the size of the application window to 800 pixels wide and 600 pixels tall, providing ample space for all the UI elements and data display.
root.configure(bg="#4CB4B4", padx=20, pady=30) # Set the background color of the application window to a light teal color using a hex code, and add padding around the edges of the window to create some space between the content and the borders.

tk.Label(root, text="Monthly Expense Tracker", font=("Arial", 16)).pack(pady=10)   # Add a label at the top of the window with the text "Monthly Expense Tracker" in Arial font size 16, and add vertical padding below it to create space before the next UI element.

# Month
tk.Label(root, text="Month").pack()   # Add a label for the month input field with the text "Month" and pack it into the window, which will be followed by an entry field for the user to input the month name.
month_entry = tk.Entry(root)      # Create an entry widget for the user to input the month name, which will be used to save and analyze expenses for that specific month.
month_entry.pack(pady=10)       # Pack the month entry widget into the window and add vertical padding below it to create space before the next UI element.

# Budget
tk.Label(root, text="Monthly Budget").pack()
budget_entry = tk.Entry(root)
budget_entry.pack(pady=10)

# Category
tk.Label(root, text="Category").pack()
category_entry = tk.Entry(root)
category_entry.pack(pady=10)

# Amount
tk.Label(root, text="Amount").pack()
amount_entry = tk.Entry(root)
amount_entry.pack(pady=10)

# Buttons
tk.Button(root, text="Add Expense", command=add_expense).pack(pady=5)
tk.Button(root, text="Save Month", command=save_month).pack(pady=5)
tk.Button(root, text="Analyze", command=analyze).pack(pady=5)

# Expense List
tk.Label(root, text="Expenses List").pack()
expense_list = tk.Listbox(root, width=40, height=10)
expense_list.pack(pady=10)

# Output
result_label = tk.Label(root, text="", font=("Arial", 12))   # Create a label to display results and analysis output, initially empty, with Arial font size 12 for better readability, and pack it into the window with vertical padding to create space before it. This label will be updated with messages about the current month's expenses and the analysis results when the corresponding functions are called.
result_label.pack(pady=20)

root.mainloop()   # Start the Tkinter event loop, which will keep the application running and responsive to user interactions until the user closes the window.