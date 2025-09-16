# Simple-Budget-Tracker
A project that contains a simple budget tracker that can save data into a JSON file. 

# How it's made: 
Tech used: Python, PyCharm

This Python code defines a simple command-line budget tracker called Simple_Budget_Tracker. The program allows users to manage a personal budget by adding expenses, viewing their spending details, and saving their data.

Initialization: The __init__ method sets up the initial budget and a list to store expenses, and it defines the name of the JSON file (budget_data.json) used for saving and loading data.

Loading and Saving Data: The load_budget_details method checks for a pre-existing budget_data.json file. If the file exists, it loads the saved budget and expenses. Otherwise, it prompts the user to input a new budget. The save_budget_details method saves the current budget and all added expenses to this JSON file so that the data persists between sessions.

Adding and Viewing Expenses: The add_expense method takes a description and amount, then adds them as a dictionary to the expenses list. The get_total_expenses and get_balance methods calculate the total amount spent and the remaining balance, respectively. All these details are neatly displayed to the user via the show_budget_details method.

Main Loop: The tracker method runs a continuous loop that presents a menu to the user. From this menu, users can choose to add a new expense, view their budget summary, or exit the program. Choosing to exit triggers the data-saving function before the program terminates.



