# 11. Magic Methods Create a Product class and implement str(), repr(), and eq(). Compare two products and display them properly.

class Product:

    def __init__(self, name, price):
        self.name = name
        self.price = price

    def __str__(self):
        return f"Product: {self.name}, Price: {self.price}"

    def __repr__(self):
        return f"Product ('{self.name}',{self.price})"

    def __eq__(self, secondObject):
        if self.price == secondObject.price:
            return f"Both Product's Prices are Equal"

        else:
            return f"Both Product's Prices are Different"

product1 = Product("Pen", 10)
product2 = Product("Pencil", 30)

print(product1)
print(product2)

if product1.price == product2.price:
    print("Both Product's Prices are Equal")
else:
    print("Both Product's Prices are Different")
