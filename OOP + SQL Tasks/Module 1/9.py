# Data ClassesConvert a normal Product class into a Python @dataclass with name, price, and quantity.

from dataclasses import dataclass

@dataclass
class Product:
    name: str
    price: int
    quantity: int

    def display_product(self):
        print("-----------------------------")
        print("Product Details")
        print("-----------------------------")
        print("Product Name: ", self.name)
        print("Product Price: ", self.price)
        print("Product Quantity: ", self.quantity)
        print("Total Amount: ", self.price * self.quantity)

product_name = input("Enter Product Name: ")
product_price = int(input("Enter Product Price: "))
product_quantity = int(input("Enter Product Quantity: "))

p1 = Product(product_name, product_price, product_quantity)

p1.display_product()