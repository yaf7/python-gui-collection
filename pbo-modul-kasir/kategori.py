import mysql.connector

mydb = mysql.connector.connect(
    host="localhost",
    user="root",
    password="",
    database="yafa1"
)
mycursor=mydb.cursor()

class Kategori:
    def __init__(self):
        self
    
    def select_data():
        sql="select kategori from kategori"
        mycursor.execute(sql)
        myresult= mycursor.fetchall()
        data=[]
        for x in myresult:
            data.append(str(x).replace("(","")
                        .replace("'","")
                        .replace(",","")
                        .replace(")",""))
            print(x)
        return data