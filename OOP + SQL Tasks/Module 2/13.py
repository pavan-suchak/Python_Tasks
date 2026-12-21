# 13. Inheritance + Polymorphism Create Payment with CreditCardPayment, UPIPayment, and PayPalPayment. Each implements pay() differently. Call pay() without checking the concrete type.

class Payment:
    def pay(self):
        pass

class CreditCardPayment(Payment):
    def pay(self):
        print("Payment Using Credit Card")

class UPIPayment(Payment):
    def pay(self):
        print("Payment Using UPI")

class PayPalPayment(Payment):
    def pay(self):
        print("Payment Using PayPal")

payment1 = CreditCardPayment()
payment2 = UPIPayment()
payment3 = PayPalPayment()

payment1.pay()
payment2.pay()
payment3.pay()