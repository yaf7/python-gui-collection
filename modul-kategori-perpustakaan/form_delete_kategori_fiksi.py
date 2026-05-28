from kategori_buku import kategorifiksi
from PyQt5 import QtCore, QtGui, QtWidgets
from PyQt5.QtWidgets import QMessageBox

class Ui_MainWindow(object):
    def setupUi(self, MainWindow):
        MainWindow.setObjectName("MainWindow")
        MainWindow.resize(500, 400)
        MainWindow.setStyleSheet("background-color: #f2f2f2;")

        self.centralwidget = QtWidgets.QWidget(MainWindow)
        self.centralwidget.setObjectName("centralwidget")

        # Label Utama
        self.label = QtWidgets.QLabel(self.centralwidget)
        self.label.setGeometry(QtCore.QRect(100, 20, 300, 40))
        font = QtGui.QFont()
        font.setPointSize(12)
        font.setBold(True)
        self.label.setFont(font)
        self.label.setStyleSheet("color: #333333;")

        # Input ID
        self.label_2 = QtWidgets.QLabel(self.centralwidget)
        self.label_2.setGeometry(QtCore.QRect(30, 80, 100, 30))
        self.label_2.setFont(font)
        self.lineEdit = QtWidgets.QLineEdit(self.centralwidget)
        self.lineEdit.setGeometry(QtCore.QRect(150, 80, 200, 30))
        self.lineEdit.setPlaceholderText("Masukkan ID kategori")
        self.lineEdit.setStyleSheet("padding: 5px; border: 1px solid #ccc; border-radius: 5px;")

        # Tombol Cari
        self.pushButton_2 = QtWidgets.QPushButton(self.centralwidget)
        self.pushButton_2.setGeometry(QtCore.QRect(370, 80, 80, 30))
        self.pushButton_2.setStyleSheet("background-color: #5cb85c; color: white; border-radius: 5px;")
        self.pushButton_2.setText("Cari")
        
        # Tombol Delete
        self.pushButton = QtWidgets.QPushButton(self.centralwidget)
        self.pushButton.setGeometry(QtCore.QRect(150, 300, 150, 40))
        self.pushButton.setStyleSheet("background-color: #d9534f; color: white; border-radius: 5px;")
        self.pushButton.setText("Hapus Data")

        # Label untuk menampilkan hasil pencarian
        self.label_3 = QtWidgets.QLabel(self.centralwidget)
        self.label_3.setGeometry(QtCore.QRect(30, 120, 400, 30))
        self.label_4 = QtWidgets.QLabel(self.centralwidget)
        self.label_4.setGeometry(QtCore.QRect(30, 150, 400, 30))
        self.label_5 = QtWidgets.QLabel(self.centralwidget)
        self.label_5.setGeometry(QtCore.QRect(30, 180, 400, 30))

        MainWindow.setCentralWidget(self.centralwidget)

        self.retranslateUi(MainWindow)
        QtCore.QMetaObject.connectSlotsByName(MainWindow)

        # Aksi Tombol
        self.pushButton_2.clicked.connect(self.CariData)
        self.pushButton.clicked.connect(self.DeleteData)

    def retranslateUi(self, MainWindow):
        _translate = QtCore.QCoreApplication.translate
        MainWindow.setWindowTitle(_translate("MainWindow", "Delete Kategori Fiksi"))
        self.label.setText(_translate("MainWindow", "Hapus Kategori Fiksi"))

    def CariData(self):
        id = self.lineEdit.text()
        if not id:
            QMessageBox.warning(None, "Peringatan", "Harap masukkan ID!")
            return
        try:
            data = kategorifiksi.select_data_by_id([id])
            if data:
                self.label_3.setText (f"Nama Kategori: {data[1]}")
                self.label_4.setText(f"Sub-genre: {data[2]}")
                self.label_5.setText(f"Deskripsi: {data[3]}")
            else:
                QMessageBox.information(None, "Informasi", "Data tidak ditemukan!")
        except Exception as e:
            QMessageBox.critical(None, "Error", f"Terjadi kesalahan: {str(e)}")

    def DeleteData(self):
        id = self.lineEdit.text()
        if not id:
            QMessageBox.warning(None, "Peringatan", "Harap masukkan ID!")
            return
        confirmation = QMessageBox.question(
            None,
            "Konfirmasi",
            "Apakah Anda yakin ingin menghapus data ini?",
            QMessageBox.Yes | QMessageBox.No,
        )
        if confirmation == QMessageBox.Yes:
            try:
                kategorifiksi.delete_data(id)
                QMessageBox.information(None, "Informasi", "Data berhasil dihapus!")
                self.lineEdit.clear()
                self.label_3.clear()
                self.label_4.clear()
                self.label_5.clear()
            except Exception as e:
                QMessageBox.critical(None, "Error", f"Terjadi kesalahan: {str(e)}")

if __name__ == "__main__":
    import sys
    app = QtWidgets.QApplication(sys.argv)
    MainWindow = QtWidgets.QMainWindow()
    ui = Ui_MainWindow()
    ui.setupUi(MainWindow)
    MainWindow.show()
    sys.exit(app.exec_())