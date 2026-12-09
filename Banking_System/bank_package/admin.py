class Admin():

    def __init__(self, customer):
        self.customer = customer

    def display_all_accounts(self):
        if not self.customer.accounts:
            print("No any Accounts Available")
            return

        print('----All Bank Accounts----')
        for account_number, account in self.customer.accounts.items():
            print("Account Holder Name: ", account["name"])
            print("Account Number: ", account_number)
            print("Balance: ", account["account_balance"])     
            print("----------------")   

    def display_total_bank_money(self):
        print("Total Bank Money: ", self.customer.total_money)