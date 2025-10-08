class BankAccount:
    bank_name = "Global Bank"

    def __init__(self, owner, balance=0):
        self.owner = owner
        self.balance = balance

    def deposit(self, amount):
        if amount > 0:
            self.balance += amount
            print(f"Deposited ${amount}. New balance is ${self.balance}.")
        else:
            print("Deposit amount must be positive.")

    def withdraw(self, amount):
        if amount > self.balance:
            print("Insufficient funds for this withdrawal.")
        elif amount > 0:
            self.balance -= amount
            print(f"Withdrew ${amount}. New balance is ${self.balance}.")
        else:
            print("Withdrawal amount must be positive.")

    def show_balance(self):
        print(f"{self.owner}'s current balance: ${self.balance}")

account1 = BankAccount("Alice", 100)
account2 = BankAccount("Bob", 50)

account1.deposit(50)
account1.withdraw(30)
account1.show_balance()
account2.deposit(100)
account2.withdraw(200) 