# Program 47: Bank Account Class
class BankAccount:
    def __init__(self, owner, balance=0):
        self.owner = owner
        self.balance = balance

    def deposit(self, amount):
        self.balance += amount
        print("Deposited", amount)

    def withdraw(self, amount):
        if amount > self.balance:
            print("Insufficient funds")
        else:
            self.balance -= amount
            print("Withdrew", amount)

name = input("Account holder name: ")
acc = BankAccount(name, float(input("Opening balance: ")))
acc.deposit(float(input("Deposit amount: ")))
acc.withdraw(float(input("Withdraw amount: ")))
print(f"{acc.owner}'s balance = {acc.balance}")
