class BankAccount:
    def __init__(self, account_number, initial_balance):
        self.account_number= account_number
        self.balance= initial_balance

    def deposit(self,amount):
        if amount < 0:
            print("Invalid Amount")
            return
        self.balance += amount
        print(f"Deposit{amount} into account {self.account_number}. New Balance:{self.balance}")

    def withdraw(self, amount):
        if amount < 0:
            print("Invalid Amount")
            return
        if self.balance<amount:
            print("Insufficient balance")
            return
        self.balance -= amount
        print(f"Withdraw{amount} from account{self.account_number}. New balance:{self.balance}")

    def check_balance(self):
        print(f"Account{self.account_number} balance:{self.balance}")