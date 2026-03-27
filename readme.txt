 Expense Tracker Dashboard (README)

## Project Overview

This project is a simple Expense Tracker Dashboard built using Python and Tkinter. It allows users to:

1. Add daily expenses
2. Save expenses per month
3. Calculate total spending
4. Compare spending against a budget
5. Analyze which month had the highest expenses
6. Identify the category with the highest spending

This project is beginner-friendly and demonstrates basic concepts of:

a. Python functions
b. Dictionaries (data storage)
c. GUI development using Tkinter
d. Simple data analysis


## Requirements

Before running the project, make sure you have:

 Python installed (Python 3.x recommended)
 Tkinter (comes with Python by default)
 A file named `expenses.py` with a function:

   python
def get_total(expenses):
    return sum(expenses.values())


## How to Run the Project

1. Open your terminal or command prompt
2. Navigate to your project folder
3. Run the program:

  bash
python dashboard.py


## How to Use the Application

Step 1: Enter Expense Details

 Enter a 'Category' (e.g., Food, Transport)
 Enter the 'Amount'
 Click "Add Expense"

NOTE: The expense will appear in the list.


Step 2: Save Monthly Data

 Enter the "Month" (e.g., January)
 Enter your "Monthly Budget"
 Click "Save Month"

 NOTE: Click save month after you he finished adding all the expenses fr the month.

 The system will:

1. Calculate total expenses
2. Calculate savings (Budget - Total Expenses)
3. Store the data
4. Display results in the list


Step 3: Analyze Data

 Click "Analyze"

 The system will show:

 The month with the highest spending
 Total amount spent in that month
 The category with the highest expense
 Savings for that month


## How the System Works

1. Data Storage

expenses → stores current expenses before saving
monthly_data → stores all saved months


2. Savings Calculation

    Savings are calculated as:

        python
    savings = budget - total_expenses

    If savings > 0 → you saved money
    If savings < 0 → you overspent


3. Analysis Logic

 Finds the month with the highest total spending
 Finds the highest expense category in that month

AI Prompts used

i used this prompt to understand where the error was. This was in the class of debugging.
i have written a code and i want it to analyse the monthly totals where if the months are less than 2 there is nothing to be compared with where it does not return any analysis. but if the month is more than 2 months it can return an analysis of which month had more expenses and which expense was that. This was my code in analysis.py  "# main.py

from expenses import add_expenses, get_total, get_average


print(" Monthly Expense Tracker ")

monthly_totals = []  # store totals for multiple months

num_months = int(input("How many months do you want to record? "))

for month in range(num_months):" but it is not returnng the analysis. 
    print("\n Month", month + 1, "  ")

    expenses = add_expenses()  # get category-based expenses

    total = get_total(expenses)
    average = get_average(expenses)

    monthly_totals.append(total)  # store total for trend analysis

    print("\nTotal Expenses:", total)
    print("Average Expenses:", average)

def sort_expenses(expenses):  # show sorted categories
    sorted_expenses = sorted(expenses.items(), key=lambda x: x[1], reverse=True)
    for category, amount in sorted_expenses:
        print(f"{category}: {amount}")

# analyze overall trend
def analyze_trend(monthly_totals):
    if len(monthly_totals) < 2:
        print("\n Not enough data to analyze trend.")
        return

    trend = "increasing" if monthly_totals[-1] > monthly_totals[0] else "decreasing"
    print(f"\n Overall expense trend over {len(monthly_totals)} months is: {trend}.")


  ##Understanding the problem
 i keep on getting this error when i rum my program "PS C:\Users\Jane\Profile\AI PROJECT> & C:/Users/Jane/AppData/Local/Microsoft/WindowsApps/python3.13.exe "c:/Users/Jane/Profile/AI PROJECT/dashboard.py"
Traceback (most recent call last):
  File "c:\Users\Jane\Profile\AI PROJECT\dashboard.py", line 171, in <module>
    root.mainloop()
    ~~~~~~~~~~~~~^^
  File "C:\Program Files\WindowsApps\PythonSoftwareFoundation.Python.3.13_3.13.3312.0_x64__qbz5n2kfra8p0\Lib\tkinter\__init__.py", line 1599, in mainloop       
    self.tk.mainloop(n)
    ~~~~~~~~~~~~~~~~^^^
KeyboardInterrupt" explain this error in details and how did i  come to get this error 


## Checking for dublicates, unused functions and unused code lines
code refactoring class

Do not correct the code or change anything, just check if there are any dublicates in my code and give suggestions on the lines that are not being used or repeating themselves. "import tkinter as tk
from tkinter import END, Entry, messagebox

from expenses import get_total, get_average

# Store data
expenses = {}
monthly_totals = []
all_months_expenses = []

# Add expense
def add_expense():
    category = category_entry.get()
    amount = amount_entry.get()

    if category  "" or amount   "":
        messagebox.showerror("Error", "Please fill all fields")
        return

    try:
        amount = float(amount)
    except:
        messagebox.showerror("Error", "Enter a valid number")
        return

    if category in expenses:
        expenses[category] += amount
    else:
        expenses[category] = amount

    expense_list.insert(tk.END, f"{category}: {amount}")

    category_entry.delete(0, tk.END)
    amount_entry.delete(0, tk.END)


# Save month data
monthly_data = {}

month_entry = Entry()
month_entry.pack()

def save_month():
    global expenses, monthly_data

    month = month_entry.get().strip()

    if not month:
        messagebox.showerror("Error", "Please enter a month")
        return

    if not expenses:
        messagebox.showerror("Error", "No expenses added for this month")
        return

    # Save expenses under that month
    monthly_data[month] = expenses.copy()

    messagebox.showinfo("Success", f"Expenses for {month} saved successfully!")

    # Clear current expenses for next month
    expenses.clear()
    month_entry.delete(0, END)


    try:
        budget = float(budget_entry.get())
    except:
        messagebox.showerror("Error", "Enter a valid budget")
        return

    total = get_total(expenses)

    # Savings logic
    savings = budget - total

    if savings > 0:
        savings_msg = f"Congratulations, you saved {savings}"
    else:
        savings_msg = f"This month was overspend by {abs(savings)}"

    monthly_totals.append(total)
    all_months_expenses.append(expenses.copy())

    result_label.config(
        text=f"Month Saved!\nTotal: {total}\n{savings_msg}"
    )

    # Clear for next month
    expenses = {}
    expense_list.delete(0, tk.END)
    budget_entry.delete(0, tk.END)


# ANALYSIS FUNCTION
def analyze():
    if len(monthly_totals) < 2:
        result_label.config(text="Not enough data to analyze (need at least 2 months)")
        return

    # Highest month
    max_total = max(monthly_totals)
    max_month_index = monthly_totals.index(max_total)

    # Highest category in that month
    highest_month_expenses = all_months_expenses[max_month_index]
    highest_category = max(highest_month_expenses, key=highest_month_expenses.get)
    highest_value = highest_month_expenses[highest_category]

    result_label.config(
        text=f"Month {max_month_index + 1} had highest expenses: {max_total}\n"
             f"Top category: {highest_category} ({highest_value})"
    )


# UI
root = tk.Tk()
root.title("Expense Dashboard")
root.configure(bg="#1c7b93",padx=20,pady=30)

# Desired window size
window_width = 800
window_height = 600
# Get the screen dimensions
screen_width = root.winfo_screenwidth()
screen_height = root.winfo_screenheight()
# Find the center point
center_x = int(screen_width / 2 - window_width / 2)
center_y = int(screen_height / 2 - window_height / 2)
# Set the position of the window to the center of the screen
root.geometry(f"{window_width}x{window_height}+{center_x}+{center_y}")
root.configure(bg="#4CB4B4")

tk.Label(root, text="Monthly Expense Tracker", font=("Arial", 16)).pack(pady=10)

# Category input
tk.Label(root, text="Category").pack()
category_entry = tk.Entry(root)
category_entry.pack()

# Amount input
tk.Label(root, text="Amount").pack()
amount_entry = tk.Entry(root)
amount_entry.pack()

# Budget input
tk.Label(root, text="Monthly Budget").pack()
budget_entry = tk.Entry(root)
budget_entry.pack()

# Monthly entry
tk.Label(root, text="Monthly Entry").pack()
month_entry = Entry(root)
month_entry.pack()


# Buttons
tk.Button(root, text="Add Expense", command=add_expense).pack(pady=5)
tk.Button(root, text="Save Month", command=save_month).pack(pady=5)
tk.Button(root, text="Analyze", command=analyze).pack(pady=5)

# Expense list
tk.Label(root, text="Expenses List").pack()
expense_list = tk.Listbox(root, width=40, height=10)
expense_list.pack()

# Output
result_label = tk.Label(root, text="", font=("Arial", 12))
result_label.pack(pady=20)

root.mainloop()

try:
    root.mainloop()
except KeyboardInterrupt:
    print("Program stopped manually")" 


##Ai as a thinking partner
out of this code i cannot do analysis of the month with the highest expenses and to state which expense was that. when i save the month with the list of expenses, i cannot seem to see the month band the expenses saved(i want to see them in the expense list), i want a functional function of savings where it culculates the total amount of my expenses in a month, then it fetches my budget for that month and it gets the difference which is the savings. here is my code"import tkinter as tk
from tkinter import messagebox
from expenses import get_total

# Store data
expenses = {}
monthly_data = {}

# Add expense
def add_expense():
    category = category_entry.get().strip()
    amount = amount_entry.get().strip()

    if not category or not amount:
        messagebox.showerror("Error", "Please fill all fields")
        return

    try:
        amount = float(amount)
    except:
        messagebox.showerror("Error", "Enter a valid number")
        return

    expenses[category] = expenses.get(category, 0) + amount

    expense_list.insert(tk.END, f"{category}: {amount}")

    category_entry.delete(0, tk.END)
    amount_entry.delete(0, tk.END)


# Save month data
def save_month():
    global expenses

    month_name = month_entry.get().strip()

    if not month_name:
        messagebox.showerror("Error", "Please enter a month")
        return

    if not expenses:
        messagebox.showerror("Error", "No expenses added")
        return

    try:
        budget = float(budget_entry.get())
    except:
        messagebox.showerror("Error", "Enter a valid budget")
        return

    total = get_total(expenses)
    savings = budget - total

    monthly_data[month_name] = {
        "expenses": expenses.copy(),
        "total": total,
        "budget": budget,
        "savings": savings
    }

    if savings > 0:
        msg = f"Saved {savings}"
    else:
        msg = f"Overspent by {abs(savings)}"

    result_label.config(
        text=f"{month_name} Saved!\nTotal: {total}\n{msg}"
    )

    # Reset for next month
    expenses.clear()
    expense_list.delete(0, tk.END)
    budget_entry.delete(0, tk.END)
    month_entry.delete(0, tk.END)


# ANALYSIS FUNCTION (FIXED)
def analyze():
    if len(monthly_data) < 2:
        result_label.config(text="Need at least 2 months for analysis")
        return

    # Highest spending month
    highest_month = max(
        monthly_data,
        key=lambda m: monthly_data[m]["total"]
    )

    highest_total = monthly_data[highest_month]["total"]

    # Highest category in that month
    expenses_in_month = monthly_data[highest_month]["expenses"]
    top_category = max(expenses_in_month, key=expenses_in_month.get)
    top_value = expenses_in_month[top_category]

    result_label.config(
        text=f"{highest_month} had highest expenses: {highest_total}\n"
             f"Top category: {top_category} ({top_value})"
    )


# UI SETUP
root = tk.Tk()
root.title("Expense Dashboard")
root.geometry("800x600")
root.configure(bg="#4CB4B4", padx=20, pady=30)

tk.Label(root, text="Monthly Expense Tracker", font=("Arial", 16)).pack(pady=10)

# Month
tk.Label(root, text="Month").pack()
month_entry = tk.Entry(root)
month_entry.pack(pady=10)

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
result_label = tk.Label(root, text="", font=("Arial", 12))
result_label.pack(pady=20)

root.mainloop()"....... add those functionalities and i want to see every output i have indicated


## Learning a new library

I am interested in learning a new library in python which can allow me to create a graphical user interface without necessarilly using html and css in my code.  I have researched about tkinter and i have analysed the library to be an inbuilt GUI in python. Give me examples of how i can apply it in my project and understand what i will be doing

##Understanding how and why

This is my project where i am doing a project related to data analysis. i keep on getting this error"PS C:\Users\Jane\Profile\AI PROJECT> & C:/Users/Jane/AppData/Local/Microsoft/WindowsApps/python3.13.exe "c:/Users/Jane/Profile/AI PROJECT/dashboard.py" Exception in Tkinter callback Traceback (most recent call last): File "C:\Program Files\WindowsApps\PythonSoftwareFoundation.Python.3.13_3.13.3312.0_x64__qbz5n2kfra8p0\Lib\tkinter\__init__.py", line 2079, in __call__ return self.func(*args) ~~~~~~~~~^^^^^^^ File "c:\Users\Jane\Profile\AI PROJECT\dashboard.py", line 88, in analyze if month < 2: ^^^^^^^^^ TypeError: '<' not supported between instances of 'method' and 'int'" and this is my whole project"from calendar import month