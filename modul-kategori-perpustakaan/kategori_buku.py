import mysql.connector

mydb = mysql.connector.connect(
    host = "localhost",
    user="root",
    password="",
    database="buku"
)
mycursor = mydb.cursor()

class kategori_buku:
    def __init__(self):
        self
    
    def insert_data(val1,val2):
        sql ="INSERT INTO kategori_buku (id_kategori, nama_kategori) VALUES (%s, %s)"
        val = (val1,val2)
        mycursor.execute(sql, val)
        mydb.commit()
        print(mycursor.rowcount, "Data berhasil ditambahkan....")

class kategorifiksi(kategori_buku):
    def __init__(self):
        self
    
    
    def select_data():
        sql = "SELECT * FROM kategori_fiksi"
        mycursor.execute(sql)
        myresult = mycursor.fetchall()
        return myresult

    def insert_data(val1,val2,val3,val4,val5):
        sql = "INSERT INTO kategori_fiksi (id_kategori, nama_kategori, judul_buku, sub_genre, deskripsi) VALUES (%s, %s, %s, %s, %s)"
        val = (val1,val2,val3,val4,val5)
        mycursor.execute(sql, val)
        mydb.commit()
        print(mycursor.rowcount, "Data berhasil ditambahkan ke kategori_fiksi.")

    def update_data(val1,val2,val3,val4,val5):
        sql = "UPDATE kategori_fiksi SET nama_kategori = %s,judul_buku = %s, sub_genre = %s, deskripsi = %s WHERE id_kategori = %s"
        val = (val1,val2,val3,val4,val5)
        mycursor.execute(sql, val)
        mydb.commit()
        print(mycursor.rowcount, "Data berhasil diupdate di kategori_fiksi.")

    def delete_data(val1):
        sql = "DELETE FROM kategori_fiksi WHERE id_kategori = %s"
        val = (val1,)
        mycursor.execute(sql, val)
        mydb.commit()
        print(mycursor.rowcount, "Data berhasil dihapus dari kategori_fiksi.")

    def select_data_by_id(val1):
        sql = "SELECT id_kategori, nama_kategori, judul_buku, sub_genre, deskripsi FROM kategori_fiksi WHERE id_kategori = %s"
        val = (val1)
        mycursor.execute(sql, val)
        myresult = mycursor.fetchone()
        return myresult

class kategorinonfiksi(kategori_buku):
    def __init__(self):
        self

    def select_data():
        sql = "SELECT * FROM kategori_nonfiksi"
        mycursor.execute(sql)
        myresult = mycursor.fetchall()
        return myresult

    def insert_data(val1,val2,val3,val4,val5):
        sql = "INSERT INTO kategori_nonfiksi (id_kategori, nama_kategori, judul_buku, bidang, deskripsi) VALUES (%s, %s, %s, %s, %s)"
        val = (val1,val2,val3,val4,val5)
        mycursor.execute(sql, val)
        mydb.commit()
        print(mycursor.rowcount, "Data berhasil ditambahkan ke kategori_nonfiksi.")

    def update_data(val1,val2,val3,val4,val5):
        sql = "UPDATE kategori_nonfiksi SET nama_kategori = %s,judul_buku = %s, bidang = %s, deskripsi = %s WHERE id_kategori = %s"
        val = (val1,val2,val3,val4,val5)
        mycursor.execute(sql, val)
        mydb.commit()
        print(mycursor.rowcount, "Data berhasil diupdate di kategori_nonfiksi.")

    def delete_data(val1):
        sql = "DELETE FROM kategori_nonfiksi WHERE id_kategori = %s"
        val = (val1,)
        mycursor.execute(sql, val)
        mydb.commit()
        print(mycursor.rowcount, "Data berhasil dihapus dari kategori_nonfiksi.")

    def select_data_by_id(val1):
        sql = "SELECT id_kategori, nama_kategori, judul_buku, deskripsi FROM kategori_fiksi WHERE id_kategori = %s"
        val = (val1)
        mycursor.execute(sql, val)
        myresult = mycursor.fetchone()
        return myresult
    
    