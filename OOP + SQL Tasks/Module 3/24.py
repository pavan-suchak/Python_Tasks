# 24. Transaction Management + SQL Implement create order → create order items → process payment → update order status. If any database operation fails, roll back the entire transaction.

import mysql.connector

mydb = mysql.connector.connect(
    host = "localhost",
    user = "root",
    password = "Pavan@123",
    database= "sql_tasks_5"
)

mycursor = mydb.cursor()

mycursor.execute("CREATE DATABASE sql_tasks_5")

mycursor.execute("CREATE TABLE orders(id INT PRIMARY KEY AUTO_INCREMENT, customer_id INT NOT NULL,status VARCHAR(10))")

mycursor.execute("CREATE TABLE order_items (id INT PRIMARY KEY AUTO_INCREMENT, order_id INT, product_id INT, quantity INT, FOREIGN KEY (order_id) REFERENCES orders(id))")

mycursor.execute("CREATE TABLE payments (id INT PRIMARY KEY AUTO_INCREMENT, order_id INT, amount DECIMAL(10,2), status VARCHAR(20), FOREIGN KEY (order_id) REFERENCES orders(id))")

try:
    mydb.start_transaction()

    sql = ("INSERT INTO orders (customer_id, status) VALUES (%s, %s)")
    val = (1, "pending")

    mycursor.execute(sql, val)
    order_id = mycursor.lastrowid


    sql = ("INSERT INTO order_items (order_id, product_id, quantity) VALUES (%s, %s, %s)")
    val = (order_id, 101, 3)

    mycursor.execute(sql, val)


    sql = ("INSERT INTO payments (order_id, amount, status) VALUES (%s, %s, %s)")
    val = (order_id, 1500, "success")

    mycursor.execute(sql, val)


    sql = ("UPDATE orders SET status = %s WHERE id = %s")
    val = ("completed", order_id)

    mycursor.execute(sql, val)
    mydb.commit()

    print("Your Order has been Placed Successfully")

except Exception as e:
    mydb.rollback()

    print("Transaction Failed", e)
    print("All the changes is rolled back")