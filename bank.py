from bank_account import BankAccount

class Bank:
    def __init__(self):
        self.accounts ={}

    def create_account(self, account_number, initial_balance):
        if account_number in self.accounts:
            print("Account Already Exists")
            return
        self.accounts[account_number]=BankAccount(account_number,initial_balance)
        print(f"Account{account_number} Created With Initial Balance{initial_balance}")

    def deposit(self,account_number,amount):
        if account_number not in self.accounts:
            print("Account Doesn't Exist")
            return
        self.accounts[account_number].deposit(amount)

    def withdraw(self, account_number,amount):
        if account_number not in self.accounts:
            print("Account Doesn't Exist")
            return
        self.accounts[account_number].withdraw(amount)

    def check_balance(self,account_number):
        if account_number not in self.accounts:
            print("Account Doesn't Exist")
            return
        self.accounts[account_number].check_balance()

    def transfer(self, from_account_number, to_account_number, amount):
        if from_account_number not in self.accounts or to_account_number not in self.accounts:
            print("One Or Both Accounts Don't Exist")
            return
        if self.accounts[from_account_number].balance<amount:
            print("Insufficient Balance For Transfer")
            return
            self.accounts[from_account_number].withdraw(amount)
            self.accounts[to_account_number]. deposit(amount)
            print(f"Transfeerred{amount} From Account{from_account_number} To Account {to_account_number}")
