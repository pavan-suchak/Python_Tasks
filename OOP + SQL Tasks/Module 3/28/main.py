# 28. Plugin-Style Payment System Support Stripe, PayPal, Razorpay, and UPI. New providers must be addable without modifying core order-processing code.

from payment_providers import Stripe, PayPal, Razorpay, Upi
from service import PaymentService

payment = PaymentService()

payment.add_serviceProvidor("stripe", Stripe())
payment.add_serviceProvidor("paypal", PayPal())
payment.add_serviceProvidor("razorpay", Razorpay())
payment.add_serviceProvidor('upi', Upi())

amount = float(input("Enter Amount: "))

print("1.Stripe\n2.PayPal\n3.RazorPay\n4.UPI")

payment_method = int(input("Select Payment Method (1,2,3,4): "))

if payment_method == 1:
    payment.process_payment("stripe", amount)

elif payment_method == 2:
    payment.process_payment("paypal", amount)

elif payment_method == 3:
    payment.process_payment("razorpay", amount)

elif payment_method == 4:
    payment.process_payment("upi", amount)

else:
    print("Please Select Valid Choice")