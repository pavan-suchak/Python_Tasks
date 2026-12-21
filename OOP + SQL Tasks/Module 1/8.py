# 8. CompositionCreate Car containing an Engine object. Car should use composition instead of inheriting from Engine.

class Engine:

    def start(self):
        print("Engine is Started")

class Car:

    def __init__(self, company, engine):
        self.company = company
        self.engine = Engine()

    def display_car(self):
        print("Car Company: ", self.company)
    
    def start_car(self):
        self.engine.start()

e1 = Engine()
c1 = Car("BMW", e1)
c1.display_car()
c1.start_car()