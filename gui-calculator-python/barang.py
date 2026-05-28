import sqlite3

class Barang:
    def __init__(self, db_name="database.db"):
        self.db_name = db_name

    def insert_data(self, nama_barang, harga, id_kategori):
        conn = sqlite3.connect(self.db_name)
        cursor = conn.cursor()
        cursor.execute(
            "INSERT INTO barang (nama_barang, harga, id_kategori) VALUES (?, ?, ?)",
            (nama_barang, harga, id_kategori)
        )
        conn.commit()
        conn.close()

    def select_data_by_id(self, id_barang):
        conn = sqlite3.connect(self.db_name)
        cursor = conn.cursor()
        cursor.execute("SELECT * FROM barang WHERE id_barang=?", (id_barang,))
        data = cursor.fetchone()
        conn.close()
        return data

    def update_data(self, id_barang, nama_barang, harga, id_kategori):
        conn = sqlite3.connect(self.db_name)
        cursor = conn.cursor()
        cursor.execute(
            "UPDATE barang SET nama_barang=?, harga=?, id_kategori=? WHERE id_barang=?",
            (nama_barang, harga, id_kategori, id_barang)
        )
        conn.commit()
        conn.close()

    def delete_data(self, id_barang):
        conn = sqlite3.connect(self.db_name)
        cursor = conn.cursor()
        cursor.execute("DELETE FROM barang WHERE id_barang=?", (id_barang,))
        conn.commit()
        conn.close()
