# 18. OOP + SQL Relationships Create Customer, Order, OrderItem, and Product objects loaded from SQL so customer.orders, order.items, and item.product work.

import mysql.connector

mydb = mysql.connector.connect(
    host = "localhost",
    user = "root",
    password = "Pavan@123",
    database = "sql_tasks_4"
)

mycursor = mydb.cursor()

mycursor.execute("CREATE DATABASE sql_tasks_4")

mycursor.execute("CREATE TABLE customers (id INT PRIMARY KEY AUTO_INCREMENT, name VARCHAR(30))")

mycursor.execute("CREATE TABLE products (id INT PRIMARY KEY AUTO_INCREMENT, name VARCHAR(30), price DECIMAL(10,2))")

mycursor.execute("CREATE TABLE orders (id INT PRIMARY KEY AUTO_INCREMENT, customer_id INT, FOREIGN KEY (customer_id) REFERENCES customers(id))")

mycursor.execute("CREATE TABLE order_items (id INT PRIMARY KEY AUTO_INCREMENT, order_id INT, product_id INT, quantity INT, FOREIGN KEY (order_id) REFERENCES orders(id), FOREIGN KEY (product_id) REFERENCES products(id))")


sql = ("INSERT INTO customers (name) VALUES (%s)")
val = [("Pavan",), ("Rahul",)]

mycursor.executemany(sql, val)
mydb.commit()


sql = ("INSERT INTO products (name, price) VALUES (%s, %s)")
val = [("Keyboard", 1000), ("Pendrive", 1500)]

mycursor.executemany(sql, val)
mydb.commit()


sql = ("INSERT INTO orders (customer_id) VALUES (%s)")
val = [(1,), (1,), (2,)]

mycursor.executemany(sql, val)
mydb.commit()


sql = ("INSERT INTO order_items (order_id, product_id, quantity) VALUES (%s, %s, %s)")
val = [(1,1,1), (1,2,2), (2,2,1), (3,1,1)]

mycursor.executemany(sql, val)
mydb.commit()


class Product:

    def __init__(self, id, name, price):
        self.id = id
        self.name = name
        self.price = price

class OrderItem:

    def __init__(self, product):
        self.product = product

class Order:

    def __init__(self, id):
        self.id = id
        self.items = []

class Customer:

    def __init__(self, id, name):
        self.id = id
        self.name = name
        self.orders = []


mycursor.execute("SELECT * FROM customers")
all_customers = mycursor.fetchall()
customers = {}

for row in all_customers:
    customers[row[0]] = Customer(row[0], row[1])

mycursor.execute("SELECT * FROM orders")
all_orders = mycursor.fetchall()
orders = {}

for row in all_orders:
    order = Order(row[0])
    orders[row[0]] = order
    customers[row[1]].orders.append(order)

mycursor.execute("SELECT order_items.order_id, products.id, products.name, products.price FROM order_items JOIN products on order_items.product_id = products.id")

result = mycursor.fetchall()

for row in result:
    product = Product(row[1], row[2], row[3])
    item = OrderItem(product)
    orders[row[0]].items.append(item)

print("----------------------")
print("Customers all details:")
print("----------------------")

for customer in customers.values():
    print("Customer ID: ",customer.id)
    print("Customer Name: ",customer.name)

    for order in customer.orders:
        print("Order ID:", order.id)

        for product in order.items:
            print("Product ID: ",product.product.id)
            print("Product Name: ",product.product.name)
            print("Product Price: ",product.product.price)
        print("\n")