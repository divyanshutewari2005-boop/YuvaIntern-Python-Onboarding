# Bank Account System

class BankAccount:

    def __init__(self, name, balance=0):
        self.name = name
        self.balance = balance

    def deposit(self, amount):
        if amount > 0:
            self.balance += amount
            print("Amount deposited successfully.")
        else:
            print("Enter a positive amount.")

    def withdraw(self, amount):
        if amount <= 0:
            print("Enter a positive amount.")
        elif amount <= self.balance:
            self.balance -= amount
            print("Withdrawal successful.")
        else:
            print("Insufficient balance.")

    def show_balance(self):
        print("Account Holder:", self.name)
        print("Available Balance:", self.balance)


account = BankAccount("Divyanshu", 5000)

account.show_balance()
account.deposit(2000)
account.withdraw(1500)
account.show_balance()