import mysql.connector

mydb = mysql.connector.connect(
    host="localhost",
    user="root",
    password="",
    database="buku"
)
mycursor = mydb.cursor()

class User:
    def __init__(self, id, username, password, level):
        self.id = id
        self.username = username
        self.password = password
        self.level = level

    @staticmethod
    def login(username, password):
        sql = "SELECT level FROM users WHERE username = %s AND password = %s"
        val = (username, password)
        mycursor.execute(sql, val)
        level = mycursor.fetchone()
        return str(level[0]) if level else None

    @staticmethod
    def select_data():
        sql = "SELECT * FROM users"
        mycursor.execute(sql)
        return mycursor.fetchall()

    @staticmethod
    def insert_data(nama, username, password, level):
        sql = "INSERT INTO users (nama, username, password, level) VALUES (%s, %s, %s, %s)"
        val = (nama, username, password, level)
        mycursor.execute(sql, val)
        mydb.commit()

    @staticmethod
    def update_data(nama, password, level, username):
        sql = "UPDATE users SET nama = %s, password = %s, level = %s WHERE username = %s"
        val = (nama, password, level, username)
        mycursor.execute(sql, val)
        mydb.commit()

    @staticmethod
    def delete_data(username):
        sql = "DELETE FROM users WHERE username = %s"
        val = (username,)
        mycursor.execute(sql, val)
        mydb.commit()

    @staticmethod
    def select_data_by_nama(nama):
        sql = "SELECT nama, username, password, level FROM users WHERE nama = %s"
        val = (nama,)
        mycursor.execute(sql, val)
        return mycursor.fetchone()