# Open account
# login using account number and password
# logout
# add/withdraw money
# close account
# transfer amount
# keep track of transactions (all)
# maintain total amount of money that bank has
# take loan from bank at 7% interest rate for a time periode and pay EMIs

from .validation import validate_name, validate_password, validate_account_number, validate_years, validate_amount

class Customer:

    def __init__(self):
        self.accounts = {}
        self.transactions = {}
        self.account_count = 10000001
        self.total_money = 0
        self.loan_count = 1001


    def create_account(self, name, password):

        if not validate_name(name):
            print("Invalid Name")
            return

        if not validate_password(password):
            print("Password Must Contain atleast 8 characters with mix characters")
            return

        account_number = self.account_count

        self.accounts[account_number] = {"name": name, "password": password, "account_balance": 0}
        self.transactions[account_number] = []
        self.account_count+=1
        
        print("Congratulations, Account Created Succeessfully!, Account Number is: ", account_number)


    def login_account(self, account_number, password):

        if not validate_account_number(str(account_number)):
            print("Invalid Account Number")
            return False

        # account_number = int(account_number)
        
        if account_number in self.accounts:
            if self.accounts[account_number]["password"] == password:
                print("Account Login Successful")
                return True
            
        print("Invalid Password")
        return False


    def show_account_details(self, account_number):
        
        if account_number not in self.accounts:
            print("Account Not Found")
            return
        
        account = self.accounts[account_number]

        print("----Account Details----")
        print("Account Number: ", account_number)
        print("Account Holder Name: ", account["name"])
        print("Account Balance: ", account["account_balance"])

        if "loan" in account:
            print("Loan ID: ", account["loan"]["loan_id"])
            print("Loan Amount: ", account["loan"]["loan_amount"])
            print("Remaining Loan: ",account["loan"]["remaining_amount"])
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

        if not validate_amount(deposit_amount):
            print("Invalid Deposit Amount")
            return
        
        self.accounts[account_number]["account_balance"] += deposit_amount
        self.total_money += deposit_amount
        self.transaction_history(account_number, "Deposit", deposit_amount)

        print("Amount deposited with ", deposit_amount  )
        print("Current Balance: ", self.accounts[account_number]["account_balance"])


    def withdraw_money(self, account_number, withdraw_amount):

        if account_number not in self.accounts:
            print("Account Not Found")
            return

        if not validate_amount(withdraw_amount):
            print("Invalid Withdrawal Amount")
            return

        account = self.accounts[account_number]

        if withdraw_amount > self.accounts[account_number]["account_balance"]:
            print("Insufficient balance")
            return

        self.accounts[account_number]["account_balance"] -= withdraw_amount
        self.total_money -= withdraw_amount
        self.transaction_history(account_number, "Withdrawal", withdraw_amount)

        print("Amount Withdrawn Successfully")
        print("Current Balance: ", self.accounts[account_number]["account_balance"])

        
    def transfer_money(self, sender_acc_number, receiver_acc_number, transfer_amount):

        if sender_acc_number not in self.accounts or receiver_acc_number not in self.accounts:
            
            print("Invalid Account Number")
            return

        if sender_acc_number == receiver_acc_number:
            print("You cannot transfer money to the Same Account ")
            return

        if not validate_amount(transfer_amount):
            print("Invalid Transfer Amount")
            return

        if transfer_amount > self.accounts[sender_acc_number]["account_balance"]:
            print('Insufficient Balance')
            return

        self.accounts[sender_acc_number]["account_balance"] -= transfer_amount
        self.accounts[receiver_acc_number]["account_balance"] += transfer_amount

        self.transaction_history(sender_acc_number, "Money Sent", transfer_amount)
        self.transaction_history(receiver_acc_number, "Money Received ", transfer_amount)

        print("Money Transferred Successfully")
        print("Current Balance: ", self.accounts[sender_acc_number]["account_balance"])

    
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
            print("Type: ", record["transaction_type"])
            print("Amount: ", record["amount"])


    def take_loan(self, account_number, loan_amount, years):
        if account_number not in self.accounts:
            print('Account Not Found')
            return

        if not validate_amount(loan_amount):
            print("Invalid Loan Amount Amount")
            return

        if not validate_years(years):
            print("Invalid Loan Period")
            return

        years = int(years)
        account = self.accounts[account_number]

        if "loan" in account and self.accounts[account_number]["loan"]["remaining_amount"] > 0: 
            print("You already have active bank loan")
            return

        interest = (loan_amount * 7 * years) / 100
        total_amount = loan_amount + interest
        months = years * 12
        emi = round(total_amount / months, 2)

        loan_id = self.loan_count
        self.loan_count += 1

        account["loan"] = {
            "loan_id": loan_id,
            "loan_amount": loan_amount,
            "remaining_amount": round(total_amount, 2),
            "emi": emi,
            "months": months
        }

        account["account_balance"] += loan_amount
        self.total_money += loan_amount
        self.transaction_history(account_number, "Loan Received", loan_amount)

        print("Loan Approved By Bank")
        print("Loan ID: ", loan_id)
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
        
        account = self.accounts[account_number]

        if "loan" not in account or account["loan"]["remaining_amount"] <= 0:
            print("You have no any active loan")
            return

        loan = account['loan']
        emi = min(loan["emi"], loan["remaining_amount"])

        if account["account_balance"] < emi:
            print("Insufficient Balance, You cannot pay EMI")
            return

        account["account_balance"] -= emi
        loan["remaining_amount"] = round(loan["remaining_amount"] - emi, 2)
        loan["months"] -= 1

        self.total_money -= emi

        self.transaction_history(account_number, "Emi payment", emi)

        print("EMI Paid Successfully")
        print("Emi Paid: ", emi)
        print("Remaining Loan is: ", loan["remaining_amount"])
        print("Remaining Months: ", loan["months"])

        if loan["remaining_amount"] <= 0:
            loan["remaining_amount"] = 0
            loan["months"] = 0
            print("Your loan is Completely Paid")


    def close_account(self, account_number):

        if account_number not in self.accounts:
            print("Account Not Found")
            return

        account = self.accounts[account_number]

        if "loan" in account and account["loan"]["remaining_amount"] > 0:
            print("Please Pay the Remaining EMIs first to close the Account")
            return
        
        balance = account["account_balance"]
        self.total_money -= balance

        del self.accounts[account_number]
        del self.transactions[account_number]

        print('Account Closed Successfully')
        print("Account Balance Returned to the Account Holder ", balance)