from bank_package.customer import Customer
from bank_package.admin import Admin
from bank_package.validation import validate_name, validate_password, validate_account_number, validate_amount, validate_years

customer = Customer()
admin  = Admin(customer)

while True:

    print("\n----Welcome to the Bank----")
    print("1.Create Account\n2.Login Account\n3.Admin Login\n4.Exit\n")

    choice = input("Select Choice (1, 2, 3, 4):")

    if choice == "1":

        while True:

            name = input("Enter Your Full Name: ").strip()
            if validate_name(name):
                break

            # print("Name Cannot be empty")
            print("Invalid Name! Only Alphabets characters are allowed")

        while True:

            password = input("Create 8 digit Password with Mix characters: ")
            if validate_password(password):
                break
            
            print("Password must contain atleast 8 characters with uppercase, lowercase, digit and special character without space")

        customer.create_account(name, password)

    elif choice == "2":

        while True:

            account_number = input("Enter Account Number: ").strip()

            if not validate_account_number(account_number):
                print("Account number must contain exactly 8 digits")
                continue

            account_number = int(account_number)

            if account_number not in customer.accounts:
                print("No account Found with this Account Number")
                continue

            break

            # try:
            #     account_number = input("Enter Account Number: ")

            #     if validate_account_number(account_number):
            #         break

            #     print("Account number must contain exactly 8 digits")

            #     if account_number not in customer.accounts[account_number]:
            #         print("No account Found with this Account Number")
            #         break
                
            # except ValueError:
            #     print("Please Enter Valid Account Number")

        while True:

            password = input("Enter Password: ")

            if validate_password(password):
                break
            
            # print("Password must contain atleast 8 characters with uppercase, lowercase, digit and special character")
            print("Invalid Password")

        if customer.login_account(account_number, password):

            while True:
                print("---------------------")
                print("1.Show Account Details\n2.Check Account Balance\n3.Deposit Money\n4.Withdraw Money\n5.Transfer Money\n6.Chcek Transaction History\n7.Take Loan\n8.Pay Loan EMI\n9.Close Account\n10.Log Out\n")

                customer_choice = input("Select Option [1-10]:")

                if customer_choice == "1":
                    customer.show_account_details(account_number)

                elif customer_choice == "2":
                    customer.check_balance(account_number)

                elif customer_choice == "3":

                    while True:
                        try:
                            deposit_amount = float(input("Enter Amount to Deposit: "))

                            if validate_amount(deposit_amount):
                                break

                            print("Amount must be greater than zero")

                        except ValueError:
                            print("Please Enter a valid amount")

                    customer.deposit_money(account_number, deposit_amount)

                elif customer_choice == "4":

                    while True:

                        try:
                            withdraw_amount = float(input("Enter Amount to Withdraw: "))
                            
                            if validate_amount(withdraw_amount):
                                break

                            print("Amount must be greater than zero")

                        except ValueError:
                            print("Please Enter a valid Amount")
                    
                    customer.withdraw_money(account_number, withdraw_amount)

                elif customer_choice == "5":

                    while True:

                        receiver_acc_number = input("Enter Receiver's Account No: ")

                        if not validate_account_number(receiver_acc_number):
                            print("Account number must contain exactly 8 digits")
                            continue

                        receiver_acc_number = int(receiver_acc_number)

                        if receiver_acc_number not in customer.accounts:
                            print("Receiver's Account not exist")
                            continue

                        if receiver_acc_number == account_number:
                            print("You cannot transfer money to the Same Account ")
                            continue

                        break

                        # if validate_account_number(receiver_acc_number):
                        #     receiver_acc_number = int(account_number)
                        #     break

                        # if sender_acc_number == receiver_acc_number:
                        #     print("You cannot transfer money to the Same Account ")
                        #     return
                    
                        # print("Account number must contain exactly 8 digits")
                        
                    while True:

                        try:
                            transfer_amount = float(input("Enter Transfer Amount: "))

                            if validate_amount(transfer_amount):
                                break

                            print("Amount must be greater than zero")

                        except ValueError:
                            print("Please enter a valid amount")

                    customer.transfer_money(account_number, receiver_acc_number, transfer_amount)

                elif customer_choice == "6":
                    customer.show_transaction_history(account_number)

                elif customer_choice == "7":

                    account = customer.accounts[account_number]

                    if "loan" in account and account["loan"]["remaining_amount"] > 0: 
                        print("You already have active bank loan")
                        continue

                    while True:

                        try:
                            loan_amount = float(input("Enter Loan Amount: "))

                            if loan_amount > 2000000:
                                print("You can take maximum loan of 200000 from bank")
                                continue

                            if validate_amount(loan_amount):
                                break

                            print("Loan amount must be greater than zero")

                        except ValueError:
                            print("Please Enter a valid amount")

                    while True:
                        
                        try:
                            years = input("Enter Loan Period in Years: ")

                            if int(years) > 20:
                                print("You can take loan for maximum 20 years from the bank")
                                continue

                            if validate_years(years):
                                break

                            print("Loan Period must be greater than zero years")

                        except ValueError:
                            print("Please enter a valid Year")

                    customer.take_loan(account_number, loan_amount, years)

                elif customer_choice == "8":
                    customer.pay_emi(account_number)

                elif customer_choice == "9":
                    
                    while True:

                        confirmation = input("Are you sure to Close Bank Account (yes/no): ").lower()

                        if confirmation.lower() in ["yes", "no"]:
                            break

                        print("Please Enter yes or no")

                    if confirmation == 'yes':
                        customer.close_account(account_number)

                        if account_number not in customer.accounts:
                            break

                elif customer_choice == "10":
                    print("Account Logged Out Successfully")
                    break

                else:
                    print("Invalid Choice")

    elif choice == "3":

        while True:

            admin_id = input("Enter Admin ID: ")

            if admin_id == "admin123":
                break

            print("Invalid Admin ID")

        while True:

            admin_password = input("Enter Admin Password: ")
            
            if admin_password == "1357":
                break

            print("Invalid Admin Password")

        if admin_id == "admin123" and admin_password == "1357":
            print("Admin Login Successful")

            while True:
                print("-------------------")
                print("1.Show All Accounts\n2.Check Total Bank Money\n3.Log Out\n")
                admin_choice = input("Select Option (1-3):")

                if admin_choice == "1":
                    admin.display_all_accounts()

                elif admin_choice == "2":
                    admin.display_total_bank_money()

                elif admin_choice == "3":
                    print("Account Logged Out Successfully")
                    break

                else:
                    print("Invalid Choice")
                
        else:
            print("Invalid Admin ID or Password")

    elif choice == "4":
        break

    else:
        print("Invalid Choice")