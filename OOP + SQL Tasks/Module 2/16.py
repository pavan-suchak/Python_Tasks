# 16. Repository Pattern + SQL Create User and UserRepository. Implement create(), get_by_id(), get_all(), update(), and delete().

import mysql.connector
from abc import ABC, abstractmethod

mydb = mysql.connector.connect(
    host = "localhost",
    user = "root",
    password = "Pavan@123",
    database = "sql_tasks_2"
)

mycursor = mydb.cursor()

mycursor.execute("CREATE DATABASE sql_tasks_2")

mycursor.execute("SHOW DATABASES")

mycursor.execute("CREATE TABLE users (uid INT AUTO_INCREMENT PRIMARY KEY, name VARCHAR(20), age INT, email VARCHAR(50) NOT NULL UNIQUE)")

mycursor.execute("SHOW TABLES")

class Users:

    def __init__(self, uid, name, age, email):
        self.uid = uid
        self.name = name
        self.age = age
        self.email = email

class UserRepository(ABC):

    @abstractmethod
    def add_user(self, record_detail):
        pass

    @abstractmethod
    def get_by_id(self, id):
        pass

    @abstractmethod
    def get_all(self):
        pass

    @abstractmethod
    def update(self, update_details):
        pass

    @abstractmethod
    def delete(self, id):
        pass

class InMemoryUsers(UserRepository):

    def add_user(self, record_detail):
        sql = "INSERT INTO users (name, age, email) VALUES (%s, %s, %s)"
        val = record_detail

        # mycursor.execute("USE sql_tasks_2")
        mycursor.execute(sql, val)
        mydb.commit()
        
        print("----------------------------")
        print("Record Inserted Successfully")
        print("----------------------------")

    def get_by_id(self, id):
        sql = "SELECT * FROM users WHERE uid = %s"
        val = id

        mycursor.execute(sql, val)
        fetched_record = mycursor.fetchone()
        print("----------------------------")
        print(fetched_record)
        print("----------------------------")

    def get_all(self):
        sql = "SELECT * FROM users"

        mycursor.execute(sql)
        all_fetched_records = mycursor.fetchall()

        print("----------------------------")
        for user_record in all_fetched_records:
            print(user_record)
        print("----------------------------")

    def update(self, update_details):
        sql = "UPDATE users SET name = %s, age = %s, email = %s WHERE uid = %s"
        val = update_details

        mycursor.execute(sql, val)
        mydb.commit()

        print("----------------------------")
        print("Record Updated Successfully")
        print("----------------------------")

    def delete(self, id):
        sql = "DELETE FROM users WHERE uid = %s"
        val = id

        mycursor.execute(sql, val)
        mydb.commit()

        print("----------------------------")
        print("Record Deleted Successfully")
        print("----------------------------")

obj = InMemoryUsers()
obj.add_user(("User1", 20, "user1@gmail.com"))
obj.add_user(("User2", 21, "user2@gmail.com"))
obj.get_by_id([1])
obj.get_by_id([2])
obj.get_by_id([3])
obj.get_all()
obj.update(("user3",25,"user3@gmail.com",1))
obj.delete([3])