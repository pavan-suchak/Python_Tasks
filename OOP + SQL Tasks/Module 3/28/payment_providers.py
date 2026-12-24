class Stripe:
    def payment(self, amount):
        print("Payment done using Stripe: ", amount)

class PayPal:
    def payment(self, amount):
        print("Payment done using PayPal: ", amount)

class Razorpay:
    def payment(self, amount):
        print("Payment done using Razorpay: ", amount)

class Upi:
    def payment(self, amount):
        print("Payment done using Upi: ", amount)