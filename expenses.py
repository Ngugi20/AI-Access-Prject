# expenses.py

def add_expenses():
    expenses = {}  
    
    num = int(input("How many expense categories do you have this month? "))

    for i in range(num):
        category = input("Enter expense category (e.g. Rent, Food): ")
        amount = float(input("Enter amount for " + category + ": "))
        expenses[category] = amount  # store category and amount

    return expenses


def get_total(expenses):    # Calculate total expenses by summing all the values in the expenses dictionary, which represent the amounts for each category, and return the total amount spent for the month.
    return sum(expenses.values())  


def get_average(expenses):
    return sum(expenses.values()) / len(expenses)
