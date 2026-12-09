from bank_package.customer import Customer
from bank_package.admin import Admin

customer = Customer()
admin  = Admin(customer)

while True:

    print("\n----Welcome to the Bank----")
    print("1.Create Account\n2.Login Account\n3.Admin Login\n4.Exit\n")

    choice = input("Select Choice (1, 2, 3, 4):")

    if choice == "1":

        name = input("Enter Your Full Name: ").strip()
        password = input("Careate 4 digit Password: ")

        customer.create_account(name, password)

    elif choice == "2":

        account_number = int(input("Enter Account Number: "))
        password = input("Enter Password: ")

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
                    deposit_amount = float(input("Enter Amount to Deposit: "))
                    customer.deposit_money(account_number, deposit_amount)

                elif customer_choice == "4":
                    withdraw_amount = float(input("Enter Amount to Withdraw: "))
                    customer.withdraw_money(account_number, withdraw_amount)

                elif customer_choice == "5":
                    receiver_acc_number = int(input("Enter Receiver's Account No: "))
                    transfer_amount = float(input("Enter Transfer Amount: "))

                    customer.transfer_money(account_number, receiver_acc_number, transfer_amount)

                elif customer_choice == "6":
                    customer.show_transaction_history(account_number)

                elif customer_choice == "7":
                    loan_amount = float(input("Enter Loan Amount: "))
                    years = input("Enter Loan Period in Years: ")

                    customer.take_loan(account_number, loan_amount, years)

                elif customer_choice == "8":
                    customer.pay_emi(account_number)

                elif customer_choice == "9":
                    confirmation = input("Are you sure to Close Bank Account (yes/no): ")

                    if confirmation.lower() == "yes":
                        customer.close_account(account_number)
                        break

                elif customer_choice == "10":
                    print("Account Logged Out Successfully")
                    break

                else:
                    print("Invalid Choice")

    elif choice == "3":

        admin_id = input("Enter Admin ID: ")
        admin_password = input("Enter Admin Password: ")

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
                    print("Account Loged Out Successfully")
                    break

                else:
                    print("Invalid Choice")
                
        else:
            print("Invalid Admin ID or Password")

    elif choice == "4":
        break