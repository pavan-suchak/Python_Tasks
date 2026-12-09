# Open account
# login using account number and password
# logout
# add/withdraw money
# close account
# transfer amount
# keep track of transactions (all)
# maintain total amount of money that bank has
# take loan from bank at 7% interest rate for a time periode and pay EMIs


class Customer:

    def __init__(self):
        self.accounts = {}
        self.transactions = {}
        self.account_count = 10000001
        self.total_money = 0


    def create_account(self, name, password):
        account_number = self.account_count

        self.accounts[account_number] = {"name": name, "password": password, "account_balance": 0}
        self.transactions[account_number] = []
        self.account_count+=1
        
        print("Congratulations, Account Created Succeessfully!, Account Number is: ", account_number)


    def login_account(self, account_number, password):

        account_number = int(account_number)
        
        if account_number in self.accounts:
            if self.accounts[account_number]["password"] == password:
                print("Account Login Successful")
                return True
            
        print("Invalid Account Number or Password")
        return False


    def show_account_details(self, account_number):
        
        if account_number not in self.accounts:
            print("Account Not Found")
            return
        
        account = self.accounts[account_number]

        print("----Aaccount Details----")
        print("Account Number: ", account_number)
        print("Account Holder Name: ", self.accounts["name"])
        print("Account Balance: ", self.accounts["account_balance"])

        if "loan" in account:
            print("Remaining Loan: ",account["loan"]["remaining"])
            print("Monthly EMI is: ", account["loan"]["emi"])


    def check_balance(self, account_number):

        if account_number in self.accounts:
            print("Current Balance is: ", self.accounts[account_number]["account_balance"])
        else:
            print("Account Not Found")


    def deposit_money(self, account_number, deposit_amount):
        
        if account_number not in self.accounts:
            print('Account not Found')
            return

        if deposit_amount <= 0:
            print("Amount must be greater than 0")
            return
        
        self.accounts[account_number]["account_balance"] += deposit_amount
        self.total_money += deposit_amount
        self.transaction_history(account_number, "Deposit", deposit_amount)

        print("Amount deposited with ", deposit_amount  )
        print("Current Balance: ", self.accounts[account_number]["balance"])


    def withdraw_money(self, account_number, withdraw_amount):

        if account_number not in self.accounts:
            print("Account Not Found")
            return

        if withdraw_amount <= 0:
            print("Withdraw Amount must be greater than 0")
            return

        if withdraw_amount > self.accounts[account_number]["balance"]:
            print("Insufficient balance")
            return

        self.accounts[account_number]["balance"] -= withdraw_amount
        self.total_money -= withdraw_amount
        self.transaction_history(account_number, "Withdrawal", withdraw_amount)

        print("Account Withdrawn Successfully")
        print("Current Balance: ", self.accounts[account_number]["balance"])

    
    def transfer_money(self, sender_acc_number, receiver_acc_number, transfer_amount):

        if sender_acc_number not in self.accounts or receiver_acc_number not in self.accounts:
            print("Invalid Account Number")
            return

        if sender_acc_number == receiver_acc_number:
            print("You cannot transfer money to the Same Account ")

        if transfer_amount <= 0:
            print("Enter a Valid Amount")

        if transfer_amount > self.accounts[sender_acc_number]["balance"]:
            print('Insufficient Balance')
            return

        self.accounts[sender_acc_number]["balance"] -= transfer_amount
        self.accounts[receiver_acc_number]["balance"] += transfer_amount

        self.transaction_history(sender_acc_number, "Money Sent", transfer_amount)
        self.transaction_history(receiver_acc_number, "Money Received ", transfer_amount)

        print("Money Transferred Successfully")
        print("Current Balance: ", self.accounts[sender_acc_number]["balance"])

    
    def transaction_history(self, account_number, transaction_type, amount):
        transaction_record = {"transaction_type": transaction_type, "amount": amount}

        self.transactions[account_number].append(transaction_record)


    def show_transaction_history(self, account_number):
        
        if account_number not in self.transactions:
            print("Account Not Found")
            return

        print("----Transaction History----")

        if not self.transactions[account_number]:
            print("No Transactions Found")
            return

        for record in self.transactions[account_number]:
            print("Type: ", transaction_record["transaction_type"])
            print("Amount: ", transaction_record["amount"])


    def take_loan(self, account_number, loan_amount, years):
        if account_number not in self.accounts:
            print('Account Not Found')
            return

        if loan_amount <=0:
            print("EnteR Valid Loan Amount")
            return

        if years <= 0:
            print("Enter Valid Time Period")

        account = self.accounts[account_number]

        if "loan" in account and self.accounts[account_number]["loan"]["remaining_amount"] > 0: 
            print("You already have active bank loan")
            return

        interest = (loan_amount * 7 * years) / 100
        total_amount = amount + interest
        months = years * 12
        emi = round(total_amount / months, 2)
        account["loan"] = {
            "remaining_amount": round(total_amount, 2),
            "emi": emi,
            "months": months
        }

        account["balance"] += loan_amount
        self.total_money += loan_amount
        self.transaction_history(account_number, "Loan Received", loan_amount)

        print("Loan Approved By Bank")
        print("Loan Amount: ", loan_amount)
        print("Interest Rate is 7% per year")
        print("Total Interest: ", interest)
        print("Time Period ", years, "Years")
        print("Total Repayment: ", total_amount)
        print("Total Months: ", months)
        print("Monthly EMI: ", round(emi, 2))


    def pay_emi(self, account_number):

        if account_number not in self.accounts:
            print("Account Not Found")
            return
        
        account = self.accouts[account_number]

        if "loan" not in account or account["loan"]["remaining_amount"] <= 0:
            print("You have no any active laon")
            return

        loan = account['loan']

        emi = min(loan["emi"], loan["remaining"])

        if account["balance"] <= emi:
            print("Insufficient Balance, You cannot pay EMI")
            return

        account["balance"] -= emi
        loan["remaining_amount"] = round(loan["remaining_amount"] - emi, 2)
        loan["months"] -= 1

        self.total_money -= emi

        self.transaction_history(account_number, "Emi payment", emi)

        print("EMI Paid Successfully")
        print("Emi Paid: ", emi)
        print("Remaining Loan is: ", loan["remaining_amount"])
        print("Remaining Months: ", loan["months"])

        if loan["remaining" <= 0]:
            loan["remaining"] = 0
            losn["months"] = 0
            print("Your loan is Completely Paid")


    def close_account(self, account_number):

        if account_number not in self.accounts:
            print("Account Not Found")
            return

        account = self.accounts[account_number]

        if "loan" in account and account["loan"]["remaining"] > 0:
            print("Please Pay the Remaining EMIs first to close the Account")
            return
        
        balance = self.accounts[account_number]["balance"]
        self.total_money -= balance

        del self.accounts[account_number]
        del self.transactions[account_number]

        print('Account Closed Successfully')
        print("Account Balance Returned to the Account Holder ", balance)


class Admin():

    def __init__(self, customer):
        self.customer = customer

    def display_all_accounts(self):
        if not self.accounts:
            print("No any Accounts Available")
            return

        print('----All Bank Accounts----')
        for account_number, account in self.all_accounts.items():
            print("Account Holder Name: ", account["name"])
            print("Account Number: ", account_number)
            print("Balance: ", account["balance"])        

    def display_total_bank_money(self):
        print("Total Bank Money: ", self.bank.total_money)