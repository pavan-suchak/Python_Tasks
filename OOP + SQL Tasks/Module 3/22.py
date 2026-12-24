# 22. Strategy Pattern + Polymorphism Create DiscountStrategy with NoDiscount, PercentageDiscount, and FixedDiscount. Let an order use any strategy without changing its own code.

from abc import ABC, abstractmethod

class DiscountStrategy(ABC):

    @abstractmethod
    def applyDiscount(self, amount):
        pass

class NoDiscount(DiscountStrategy):

    def applyDiscount(self, amount):
        return amount

class PercentageDiscount(DiscountStrategy):

    def applyDiscount(self, amount):
        return amount - (amount * 10/100)

class FixedDiscount(DiscountStrategy):

    def applyDiscount(self, amount):
        return amount - 100

class Order:

    def __init__(self, amount, DiscountStrategy):
        self.amount = amount
        self.DiscountStrategy = DiscountStrategy

    def calculateTotalBill(self):
        return self.DiscountStrategy.applyDiscount(self.amount)

order1 = Order(1500, NoDiscount())
order2 = Order(1500, PercentageDiscount())
order3 = Order(1500, FixedDiscount())

print("----------------------------------")
print("Order with No Discounts: ", order1.calculateTotalBill())
print("Order with Percentage Discounts: ", order2.calculateTotalBill())
print("Order with Fixed Discounts: ", order3.calculateTotalBill())
print("----------------------------------")