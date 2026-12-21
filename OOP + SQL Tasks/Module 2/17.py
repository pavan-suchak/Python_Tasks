# 17. SQL Relationships Create customers, orders, order_items, and products. Write SQL to find a customer’s orders, products in an order, order total, and most expensive order.

import mysql.connector

mydb = mysql.connector.connect(
    host = "localhost",
    user = "root",
    password = "Pavan@123",
    database = "sql_tasks_3"
)

mycursor = mydb.cursor()

mycursor.execute("CREATE DATABASE sql_tasks_3")

mycursor.execute("CREATE TABLE customers (id INT PRIMARY KEY AUTO_INCREMENT, name VARCHAR(20), phone VARCHAR(12))")

mycursor.execute("CREATE TABLE  products (id INT PRIMARY KEY AUTO_INCREMENT, name VARCHAR(20), price DECIMAL(10,2))")

mycursor.execute("CREATE TABLE orders (id INT PRIMARY KEY AUTO_INCREMENT,  customer_id INT, FOREIGN KEY (customer_id) REFERENCES customers(id))")

mycursor.execute("CREATE TABLE order_items (id INT PRIMARY KEY AUTO_INCREMENT, order_id INT, product_id INT, quantity INT, FOREIGN KEY (order_id) REFERENCES orders(id), FOREIGN KEY (product_id) REFERENCES products(id))")


sql = ("INSERT INTO customers(name, phone) VALUES (%s,%s)")
val = [("Pavan", "1111111111"), ("Amit", "2222222222"), ("Rahul", "3333333333")]

mycursor.executemany(sql, val)
mydb.commit()


sql = ("INSERT INTO products(name, price) VALUES (%s,%s)")
val = [("Phone", 20000), ("Speaker", 1000), ("Keyboard", 1200), ("Headphone", 1500)]

mycursor.executemany(sql, val)
mydb.commit()


sql = ("INSERT INTO orders(customer_id) VALUES (%s)")
val = [(1,), (1,), (2,), (3,)]

mycursor.executemany(sql, val)
mydb.commit()


sql = ("INSERT INTO order_items(order_id, product_id, quantity) VALUES (%s,%s,%s)")
val = [(1,1,1), (1,2,2), (2,3,1), (2,4,1), (3,2,3), (3,3,2), (4,1,2)]

mycursor.executemany(sql, val)
mydb.commit()

print("------------------------")
print("1.Customer's Order:")
print("------------------------")

mycursor.execute("SELECT customers.name, orders.id FROM customers JOIN orders ON customers.id = orders.customer_id")

all_orders = mycursor.fetchall()

for order in all_orders:
    print(order)


print("------------------------")
print("2.Products in an Order:")
print("------------------------")

mycursor.execute("SELECT orders.id, products.name, products.price, order_items.quantity FROM order_items JOIN orders ON order_items.order_id = orders.id JOIN products ON order_items.product_id = products.id")

products_of_order = mycursor.fetchall()

for product in products_of_order:
    print(product)


print("------------------------")
print("3.Order Total:")
print("------------------------")

mycursor.execute("SELECT orders.id, SUM(products.price * order_items.quantity) AS Total FROM orders JOIN order_items ON orders.id = order_items.order_id JOIN products ON order_items.product_id = products.id GROUP BY orders.id")

totals = mycursor.fetchall()

for total in totals:
    print(total)


print("------------------------")
print("4.Most Expensive Order:")
print("------------------------")

mycursor.execute("SELECT orders.id, SUM(products.price * order_items.quantity) AS Total FROM orders JOIN order_items ON orders.id = order_items.order_id JOIN products ON order_items.product_id = products.id GROUP BY orders.id ORDER BY total DESC LIMIT 1 ")

expensive_order = mycursor.fetchall()

for order in expensive_order:
    print(order)