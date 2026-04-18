class User:
    def __init__(self, name, email):
        self.name = name
        self.email = email
        self.expenses = []

    def add_expense(self, expense):
        self.expenses.append(expense)

class Expense:
    def __init__(self, amount, category):
        self.amount = amount
        self.category = category

class Category:
    def __init__(self, name):
        self.name = name

class ExpenseTracker:
    def __init__(self):
        self.users = []
        self.expenses = []
        self.categories = []

    def add_user(self, user):
        self.users.append(user)

    def add_category(self, category):
        self.categories.append(category)

    def get_user(self, email):
        for user in self.users:
            if user.email == email:
                return user
        return None

    def get_category(self, name):
        for category in self.categories:
            if category.name == name:
                return category
        return None

    def get_total_expenses(self, user):
        total = 0
        for expense in user.expenses:
            total += expense.amount
        return total

    def get_expenses_by_category(self, user, category_name):
        category = self.get_category(category_name)
        expenses = [expense for expense in user.expenses if expense.category == category]
        return expenses

tracker = ExpenseTracker()

user1 = User("John", "john@example.com")
tracker.add_user(user1)

category1 = Category("Food")
tracker.add_category(category1)

expense1 = Expense(100, category1)
user1.add_expense(expense1)

category2 = Category("Transport")
tracker.add_category(category2)

expense2 = Expense(50, category2)
user1.add_expense(expense2)

print(tracker.get_total_expenses(user1))
print(len(tracker.get_expenses_by_category(user1, "Food")))
print(len(tracker.get_expenses_by_category(user1, "Transport")))