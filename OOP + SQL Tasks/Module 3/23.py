# 23. Dependency Injection Create OrderService that receives Repository, PaymentService, and NotificationService through its constructor instead of creating them internally.

class Repository:

    def saveOrder(self, order):
        print("Order Saved Successfully")

class PaymentService:

    def makePayment(self, amount):
        print("Payment Successfully Processed")

class NotificationService:

    def sendNotification(self):
        print("Notification Send Successfully")


class OrderService:

    def __init__(self, repository, paymentService, notificationService):
        self.repository = repository
        self.paymentService = paymentService
        self.notificationService = notificationService

    def placeOrder(self, order, amount):
        self.repository.saveOrder(order)
        self.paymentService.makePayment(amount)
        self.notificationService.sendNotification()

repository = Repository()
payment = PaymentService()
notification = NotificationService()

orderService = OrderService(repository, payment, notification)
print("---------------------------")
orderService.placeOrder("Order1", 1500)
print("---------------------------")