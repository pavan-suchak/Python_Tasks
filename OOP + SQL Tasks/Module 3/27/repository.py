# 27. Complete Repository + Service Architecture Design API → Service → Repository → SQL Database and implement CRUD for Customer, Product, and Order.

import mysql.connector

class Repository:

    def __init__(self):
        self.mydb = mysql.connector.connect(
            host = "localhost",
            user = "root",
            password = "Pavan@123",
            database = "ecommerce"
        )

    def get_all(self, table):
        mycursor = self.mydb.cursor()

        sql = ("SELECT * FROM " + table)
        mycursor.execute(sql)
        result = mycursor.fetchall()

        return result

    def get_by_id(self, table, id):
        mycursor = self.mydb.cursor()

        sql =("SELECT * FROM " + table + " WHERE id = %s")
        val = (id,)

        mycursor.execute(sql, val)
        result = mycursor.fetchone()

        return result

    def insert_data(self, sql, val):
        mycursor = self.mydb.cursor()

        mycursor.execute(sql, val)
        self.mydb.commit()

    def update_record(self, sql, val):
        mycursor = self.mydb.cursor()

        mycursor.execute(sql, val)
        self.mydb.commit()

    def delete_record(self, table, id):
        mycursor = self.mydb.cursor()

        sql = ("DELETE FROM " + table + " WHERE id = %s")
        val = (id,)

        mycursor.execute(sql, val)
        self.mydb.commit()