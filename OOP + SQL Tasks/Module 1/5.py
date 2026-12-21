# 5. Encapsulation & PropertiesCreate a BankAccount class where balance cannot be directly changed to a negative value. Use @property tovalidate it.

class BankAccount:

    def __init__(self, balance):
        self._balance = balance

    @property
    def balance(self):
        return self._balance

    @balance.setter
    def balance(self, amount):
        if amount >= 0:
            self._balance = amount
        else:
            print("Balance Must be greater than Zero")

acc = BankAccount(10000)

print("Balance is: ", acc.balance)

# print("--------------------------")
print("\nAfter Changing Balance")
print("--------------------------")

acc.balance = 5000
print("New Balance: ", acc.balance)

# print("--------------------------")
print("\nAfter Changing Balance to Less than Zero")
print("--------------------------")

acc.balance = -5000
print("Balance: ", acc.balance, "\n")