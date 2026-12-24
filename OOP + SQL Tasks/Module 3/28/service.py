class PaymentService:

    def __init__(self):
        self.providors = {}

    def add_serviceProvidor(self, name, providor):
        self.providors[name] = providor

    def process_payment(self, name, amount):

        if name in self.providors:
            self.providors[name].payment(amount)
        else:
            print("Invalid Payment Method")