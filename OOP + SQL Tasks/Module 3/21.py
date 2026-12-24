# 21. SOLID Refactoring Refactor a large OrderService that handles orders, payments, emails, database operations, and discounts using SRP, OCP, and DIP.

from abc import ABC, abstractmethod

class Payment(ABC):
    @abstractmethod
    def payBill(self, amount):
        pass

class UpiPayment(Payment):
    def payBill(self, amount):
        print("Payment Processed Using UPI")

class CardPayment(Payment):
    def payBill(self, amount):
        print("Payment Processed Using Card")


class Discount(ABC):

    @abstractmethod
    def applyDiscount(self, amount):
        pass

class FestivalDiscount(Discount):

    def applyDiscount(self, amount):
        return amount * 0.95


class Email:
    def sendEmail(self):
        print("Order Confirmation Email Sent")


class Database:

    def saveOrder(self, order):
        print("Order Saved Successfully")


class OrderService:

    def __init__(self, database, payment, discount, email):
        self.database = database
        self.payment = payment
        self.discount = discount
        self.email = email

    def placeOrder(self, order, amount):
        amount = self.discount.applyDiscount(amount)
        self.database.saveOrder(order)
        self.payment.payBill(amount)
        self.email.sendEmail()

order_service = OrderService(Database(), UpiPayment(), FestivalDiscount(), Email())

order_service.placeOrder("order1",700)