# 12. Operator Overloading Create a Money class and implement +, -, ==, >, and < so two money objects can be compared and calculated.

class Money:

    def __init__(self, amount):
        self.amount = amount

    def __add__(self, secondAmount):
        return Money(self.amount + secondAmount.amount)
    
    def __sub__(self, secondAmount):
        return Money(self.amount - secondAmount.amount)

    def __eq__(self, secondAmount):
        return Money(self.amount == secondAmount.amount)

    def __lt__(self, secondAmount):
        return Money(self.amount < secondAmount.amount)

    def __gt__(self, secondAmount):
        return Money(self.amount > secondAmount.amount)

    def __str__(self):
        return f"Amount: {self.amount}"

money1 = Money(50)
money2 = Money(100)

print(money1 + money2)
print(money1 - money2)
print(money1 == money2)
print(money1 < money2)
print(money1 > money2)