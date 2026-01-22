from bank import Bank

def main():
    bank=Bank()

    while True:
        print("\n1. Create Account")
        print("2. Deposit")
        print("3. Withdraw")
        print("4. Check Balance")
        print("5. Transfer")
        print("6. Exit")
        choice = input("Enter Your Choice:")

        if choice == '1':
            account_number = input("Enter Account Number:")
            initial_balance= float(input("Enter Initial Balance:"))
            bank.create_account(account_number,initial_balance)

        elif choice =='2':
            account_number= input("Enter Account Number:")
            amount= float(input("Enter Deposit Amount:"))
            bank.deposit(account_number,amount)

        elif choice == '3':
            account_number= input("Enter Account Number:")
            amount= float(input("Enter Withdrawal Amount:"))
            bank.withdraw(account_number,amount)

        elif choice == '4':
            account_number= input("Enter Account Number:")
            bank.check_balance(account_number)

        elif choice == '5':
            from_account_number = input("Enter From Account Number:")
            to_account_number= input("Enter To Account Number:")
            amount = float(input("Enter Transfer Amount:"))
            bank.transfer(from_account_number,to_account_number,amount)

        elif choice == '6':
            print("Exiting Program")
            break

        else:
            print("Invalid Choice, Please Try Again!")

if __name__ == "__main__":
    main()