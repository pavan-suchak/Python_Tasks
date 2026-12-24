# 25. Advanced SQL Using the e-commerce database, write queries for top 5 customers by spending, top 5 products by sales, monthly revenue, customers who never ordered, products never purchased, and average order value.

import mysql.connector

mydb = mysql.connector.connect(
    host = "localhost",
    user = "root",
    password = "Pavan@123",
    database= "ecommerce"
)

mycursor = mydb.cursor()

mycursor.execute("CREATE DATABASE ecommerce")

mycursor.execute("CREATE TABLE customers(id INT PRIMARY KEY AUTO_INCREMENT, name VARCHAR(20))")

mycursor.execute("CREATE TABLE products (id INT PRIMARY KEY AUTO_INCREMENT, name VARCHAR(20), price DECIMAL(10,2))")

mycursor.execute("CREATE TABLE orders (id INT PRIMARY KEY AUTO_INCREMENT, customer_id INT, status VARCHAR(10), FOREIGN KEY (customer_id) REFERENCES customers(id))")

mycursor.execute("CREATE TABLE order_items(id INT PRIMARY KEY AUTO_INCREMENT, order_id INT, product_id INT, quantity INT, FOREIGN KEY (order_id) REFERENCES orders(id), FOREIGN KEY (product_id) REFERENCES products(id))")

mycursor.execute("CREATE TABLE payments (id INT PRIMARY KEY AUTO_INCREMENT, order_id INT, amount DECIMAL(10,2), status VARCHAR(10), FOREIGN KEY (order_id) REFERENCES orders(id))")


sql = ("INSERT INTO customers (name) VALUES (%s)")
val = [("Pavan",), ("Amit",), ("Rahul",), ("Priya",), ("Raj",), ("Rohit",), ("Neha",)]

mycursor.executemany(sql, val)
mydb.commit()

sql = ("INSERT INTO products (name, price) VALUES (%s, %s)")
val = [("Phone", 20000), ("Laptop", 40000), ("Speaker", 1500), ("Mouse", 700), ("Keyboard", 1000), ("Monitor", 10000)]

mycursor.executemany(sql, val)
mydb.commit()

sql = ("INSERT INTO orders (customer_id, status) VALUES (%s, %s)")
val = [(1, "completed"), (2,"completed"), (3,"completed"), (4,"completed"), (5,"completed"), (3,"completed")]

mycursor.executemany(sql, val)
mydb.commit()

mycursor.execute("ALTER TABLE orders ADD COLUMN order_date DATE")
mydb.commit()

sql = ("UPDATE orders SET order_date = %s where id = %s")
val = [
    ('2026-04-01', 1), ('2026-04-15', 2), ('2026-05-10', 3), ('2026-05-26', 4), ('2026-09-13', 5), ('2026-09-21', 6)
]

mycursor.executemany(sql, val)
mydb.commit()

sql = ("INSERT INTO order_items (order_id, product_id, quantity) VALUES (%s, %s, %s)")
val = [(1, 2, 2), (2, 3, 1), (3, 6, 3), (4, 1, 4), (5, 2, 1), (2, 4, 2)]

mycursor.executemany(sql, val)
mydb.commit()

sql = ("INSERT INTO payments (order_id, amount, status) VALUES (%s, %s, %s)")
val = [(1, 80000, "success"), (2, 2900, "success"), (3, 30000, "success"), (4, 80000, "success"), (5, 40000, "success")]

mycursor.executemany(sql, val)
mydb.commit()


print("------------------------------")
print("1. Top 5 Customers by Spending")
print("------------------------------")

mycursor.execute("SELECT customers.name, SUM(payments.amount) as total_spend FROM customers JOIN orders ON customers.id = orders.customer_id JOIN payments ON orders.id = payments.order_id WHERE payments.status = 'success' GROUP BY customers.id, customers.name ORDER BY total_spend DESC LIMIT 5")

top_five_spender = mycursor.fetchall()

for customer in top_five_spender:
    print(customer)


print("------------------------------")
print("2. Top 5 Products by Sales")
print("------------------------------")

mycursor.execute("SELECT products.name, SUM(order_items.quantity) as total_sales FROM products JOIN order_items ON products.id = order_items.product_id GROUP BY products.id, products.name ORDER BY total_sales DESC LIMIT 5")

top_file_products = mycursor.fetchall()

for product in top_file_products:
    print(product)


print("------------------------------")
print("3. Monthly Revenue")
print("------------------------------")

mycursor.execute("SELECT YEAR(orders.order_date), MONTH(orders.order_date), SUM(payments.amount) AS revenue FROM orders JOIN payments ON orders.id = payments.order_id WHERE payments.status = 'success' GROUP BY YEAR(orders.order_date), MONTH(orders.order_date) ORDER BY YEAR(orders.order_date), MONTH(orders.order_date)")

monthly_revenue = mycursor.fetchall()

for revenue in monthly_revenue:
    print(revenue)


print("------------------------------")
print("4. Customer Who Never Ordered")
print("------------------------------")

mycursor.execute("SELECT customers.name FROM customers LEFT JOIN orders ON customers.id  = orders.customer_id WHERE orders.id is NULL")

never_ordered_customer = mycursor.fetchall()

for customer in never_ordered_customer:
    print(customer)


print("------------------------------")
print("5. Products Never Purchased")
print("------------------------------")

mycursor.execute("SELECT products.name FROM products LEFT JOIN order_items ON products.id = order_items.product_id WHERE order_items.id is NULL")

never_purchased_products = mycursor.fetchall()

for product in never_purchased_products:
    print(product)
 

print("------------------------------")
print("6. Average Order Value")
print("------------------------------")

mycursor.execute("SELECT AVG(payments.amount) FROM payments WHERE payments.status = 'success'")

average_order_value = mycursor.fetchone()
print(average_order_value)