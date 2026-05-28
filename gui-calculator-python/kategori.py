import mysql.connector

mydb = mysql.connector.connect(
    host="localhost",
    user="root",
    password="",
    database="guipython"
)
mycursor = mydb.cursor()

class Kategori:

    def _init_(self):
        self

    def select_data(self):
        sql = "SELECT kategori FROM kategori"
        mycursor.execute(sql)
        myresult = mycursor.fetchall()
        data = []
        for x in myresult:
            data.append(str(x).replace("(", "")
                                   .replace("'", "")
                                   .replace(",", "")
                                   .replace(")", ""))  # hapus karakter object
        print(x)
        return data