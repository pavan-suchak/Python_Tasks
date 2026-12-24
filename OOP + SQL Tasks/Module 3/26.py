# 26. SQL Optimization Take a slow query involving customers, orders, order_items, and products. Use EXPLAIN/EXPLAIN ANALYZE and add appropriate indexes. Explain why each index helps.

import mysql.connector

mydb = mysql.connector.connect(
    host = "localhost",
    user = "root",
    password = "Pavan@123",
    database = "ecommerce"
)

mycursor = mydb.cursor()

sql = ("SELECT customers.name, orders.id, products.name, order_items.quantity FROM customers JOIN orders ON customers.id = orders.customer_id JOIN order_items ON orders.id = order_items.order_id JOIN products ON order_items.product_id = products.id")

mycursor.execute(sql)

result = mycursor.fetchall()

print("----------------------------------")
print("Before Optimization")
print("----------------------------------")

for row in result:
    print(row)

mycursor.execute("CREATE INDEX idx_customer_id ON orders(customer_id)")

mycursor.execute("CREATE INDEX idx_order_id ON order_items(order_id)")

mycursor.execute("CREATE INDEX idx_product_id ON order_items(product_id)")

mydb.commit()

result = mycursor.fetchall()

print("----------------------------------")
print("After Optimization")
print("----------------------------------")

for row in result:
    print(row)