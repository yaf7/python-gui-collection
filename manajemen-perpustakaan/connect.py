import mysql.connector
from PyQt5.QtWidgets import QMessageBox
from dashboard import Ui_Dashboard
from PyQt5 import QtCore, QtGui, QtWidgets

# MySQL connection setup
mydb = mysql.connector.connect(
    host="localhost",
    user="root",
    password="",
    database="gui"
)

mycursor = mydb.cursor()

class User:
    @staticmethod
    def login(val1, val2):
        sql = "SELECT level FROM user WHERE username = %s AND password = %s"
        val = (val1, val2)
        mycursor.execute(sql, val)
        level = mycursor.fetchone()
        return str(level[0]) if level else None

    @staticmethod
    def select_data():
        sql = "SELECT * FROM user"
        mycursor.execute(sql)
        myresult = mycursor.fetchall()
        for x in myresult:
            print(x)

    @staticmethod
    def insert_data(val1, val2, val3, val4):
        sql = "INSERT INTO user (nama, username, password, level) VALUES (%s, %s, %s, %s)"
        val = (val1, val2, val3, val4)
        mycursor.execute(sql, val)
        mydb.commit()
        print(mycursor.rowcount, "Data berhasil ditambahkan...")

    @staticmethod
    def update_data(val1, val2, val3, val4):
        sql = "UPDATE user SET nama= %s, password= %s, level = %s WHERE username = %s"
        val = (val1, val2, val3, val4)
        mycursor.execute(sql, val)
        mydb.commit()
        print(mycursor.rowcount, "Data berhasil diupdate.")

    @staticmethod
    def delete_data(val1):
        sql = "DELETE FROM user WHERE username = %s"
        value = (val1,)
        mycursor.execute(sql, value)
        mydb.commit()
        print(mycursor.rowcount, "Data berhasil dihapus")


