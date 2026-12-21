# 19. Factory Method Create PaymentFactory that returns the appropriate payment object for card, upi, or paypal.

from abc import ABC, abstractmethod

class Payment(ABC):
    @abstractmethod
    def printPaymentMethod(self):
        pass

class Card(Payment):
    def printPaymentMethod(self):
        print("This is Card Payment Method")

class Upi(Payment):
    def printPaymentMethod(self):
        print("This is Upi Payment Method")

class Paypal(Payment):
    def printPaymentMethod(self):
        print("This is Paypal Payment Method")


class PaymentFactory(ABC):
    @abstractmethod
    def makePayment(self):
        pass


class CardFactory(PaymentFactory):
    def makePayment(self):
        return Card()

class UpiFactory(PaymentFactory):
    def makePayment(self):
        return Upi()

class PaypalFactory(PaymentFactory):
    def makePayment(self):
        return Paypal()


class User:

    def __init__(self, factory: PaymentFactory):
        self.printPayment = factory.makePayment()

    def getPaymentMethod(self):
        return self.printPayment


cardFactory = CardFactory()
cardUser = User(cardFactory)
card = cardUser.getPaymentMethod()
card.printPaymentMethod()

upiFactory = UpiFactory()
upiUser = User(upiFactory)
upi = upiUser.getPaymentMethod()
upi.printPaymentMethod()

paypalFactory = PaypalFactory()
paypalUser = User(paypalFactory)
paypal = paypalUser.getPaymentMethod()
paypal.printPaymentMethod()