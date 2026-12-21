# Basic SQL + OOPCreate a products SQL table and write Python code to insert, fetch, update, and delete a product.

import mysql.connector

mydb = mysql.connector.connect(
    host = "localhost",
    user = "root",
    password = "Pavan@123",
    database = "sql_tasks"
)

mycursor = mydb.cursor()

mycursor.execute("CREATE DATABASE sql_tasks")

mycursor.execute("SHOW DATABASES")

mycursor.execute("CREATE TABLE products (pid INT AUTO_INCREMENT PRIMARY KEY, name VARCHAR(50), description VARCHAR(250), price DECIMAL(10, 2), quantity INT)")

mycursor.execute("SHOW TABLES")

sql = "INSERT INTO products(name, description, price, quantity) VALUES (%s, %s, %s, %s)"

val = [
    ('product1', 'product 1 description', 100, 10),
    ('product2', 'product 2 description', 200, 20),
    ('product3', 'product 3 description', 300, 30),
    ('product4', 'product 4 description', 400, 40),
    ('product5', 'product 4 description', 500, 50)
]

mycursor.executemany(sql, val)

mydb.commit()

print(mycursor.rowcount, "row inserted")

mycursor.execute('SELECT * FROM products')

all_records = mycursor.fetchall()

for record in all_records:
    print(record)

mycursor.execute("DELETE FROM products where pid IN(6,7,8,9,10)")
mydb.commit()

mycursor.execute('SELECT * FROM products')

all_records = mycursor.fetchall()

for record in all_records:
    print(record)

mycursor.execute("SELECT name, price from products")

all_records = mycursor.fetchall()

for record in all_records:
    print(record)

mycursor.execute("SELECT * FROM products where price > 400")

filtered_records = mycursor.fetchall()

for record in filtered_records:
    print(record)

mycursor.execute("UPDATE products set price = 1000 WHERE name = 'product1'")

mydb.commit()

mycursor.execute("SELECT * FROM products")

updated_record = mycursor.fetchall()

for record in updated_record:
    print(record)

mycursor.execute("DELETE FROM products where quantity = 50")

mydb.commit()

mycursor.execute("SELECT * FROM products")

all_records = mycursor.fetchall()

for record in all_records:
    print(record)

mycursor.execute("SELECT * FROM products order by quantity desc")

all_records = mycursor.fetchall()

for record in all_records:
    print(record)