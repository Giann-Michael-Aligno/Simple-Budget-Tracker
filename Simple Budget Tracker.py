import json

class Simple_Budget_Tracker:

    def __init__(self, _budget, _expenses): # declares your budget and expenses
        self.budget = _budget
        self.expenses = _expenses
        self.filepath = 'budget_data.json'  # defines the path to your JSON file

    def welcome_to_tracker(self): # introduces you to the tracker
        print("Welcome to Simple Budget Tracker")
        self.budget, self.expenses = self.load_budget_details(self.filepath) # loads your previous data, if none, it returns to the default values of 0
        if self.budget == 0:
            self.budget = float(input("Please enter your initial budget: "))


    def add_expense(self, _expenses, _description, _amount): # adds an expense to your budget and subtracts it as needed
        _expenses.append({"description": _description, "amount": _amount}) # this is a dictionary with description and amount
        print(f"Added expense: {_description}, Amount: {_amount}")

    def get_total_expenses(self, _expenses): # returns the sum of all expenses
        sum = 0
        for expense in _expenses:
            sum += expense["amount"]
        return sum

    def get_balance(self, _budget, _expenses): # returns the current balance you have after all expenses
        return _budget - self.get_total_expenses(_expenses)

    def show_budget_details(self, _budget, _expenses): # prints every detail with each expense and your balance
        print(f"Total Budget: {_budget}")
        print("Expenses")
        for expense in _expenses:
            print(f"- {expense['description']}: {expense['amount']}")
        print(f"Total Spent: {self.get_total_expenses(_expenses)}")
        print(f"Remaining Budget: {self.get_balance(_budget, _expenses)}")

    def load_budget_details(self, filepath): # loads the previously saved data if it exists for the tracker
        try:
            with open(filepath, 'r') as file:
                data = json.load(file)
                return data["initial_budget"], data["expenses"]
        except (FileNotFoundError, json.JSONDecodeError):
            return 0, [] # returns the default values if the file doesn't exist or has issues

    def save_budget_details(self, filepath, _budget, _expenses): # this saves the current expenses to a json file
        data = {
            'initial_budget': _budget,
            'expenses': _expenses
        }
        with open(filepath, 'w') as file:
            json.dump(data, file, indent=4)

    def tracker(self): # main loop where it asks all questions and gives the option of adding an expense, showing budget details, or saving and exiting
        while True:
            print("\nWhat would you like to do?")
            print("1. Add an expense \n2. Show budget details \n3. Exit")
            choice = input("Please enter your choice (1-3): ")

            if choice == "1":
                description = input("Please enter your expense description: ")
                amount = float(input("Please enter your expense amount: "))
                self.add_expense(self.expenses, description, amount)
            elif choice == "2":
                self.show_budget_details(self.budget, self.expenses)
            elif choice == "3":
                self.save_budget_details(self.filepath, self.budget, self.expenses)
                print("Exiting...")
                break
            else:
                print("Please enter a valid choice.")

budget = 0
expenses = []
simpleTracker = Simple_Budget_Tracker(budget, expenses)
simpleTracker.welcome_to_tracker()
simpleTracker.tracker()