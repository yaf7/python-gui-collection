from kategori_buku import kategorifiksi
from PyQt5 import QtCore, QtGui, QtWidgets

class Ui_MainWindow(object):
    def setupUi(self, MainWindow):
        MainWindow.setObjectName("MainWindow")
        MainWindow.resize(500, 400)
        MainWindow.setStyleSheet("background-color: #f4f4f9;")

        self.centralwidget = QtWidgets.QWidget(MainWindow)
        self.centralwidget.setObjectName("centralwidget")

        # Title Label
        self.label = QtWidgets.QLabel(self.centralwidget)
        self.label.setGeometry(QtCore.QRect(150, 20, 300, 30))
        font = QtGui.QFont()
        font.setPointSize(14)
        font.setBold(True)
        self.label.setFont(font)
        self.label.setStyleSheet("color: #333333;")
        self.label.setAlignment(QtCore.Qt.AlignCenter)

        # Input Fields
        self.lineEdit_id = QtWidgets.QLineEdit(self.centralwidget)
        self.lineEdit_id.setGeometry(QtCore.QRect(150, 80, 200, 30))
        self.lineEdit_id.setPlaceholderText("ID Kategori")

        self.lineEdit_nama = QtWidgets.QLineEdit(self.centralwidget)
        self.lineEdit_nama.setGeometry(QtCore.QRect(150, 120, 200, 30))
        self.lineEdit_nama.setPlaceholderText("Nama Kategori")
        
        self.lineEdit_judul = QtWidgets.QLineEdit(self.centralwidget)
        self.lineEdit_judul.setGeometry(QtCore.QRect(150, 160, 200, 30))
        self.lineEdit_judul.setPlaceholderText("Judul Buku")
        
        self.lineEdit_subgenre = QtWidgets.QLineEdit(self.centralwidget)
        self.lineEdit_subgenre.setGeometry(QtCore.QRect(150, 200, 200, 30))
        self.lineEdit_subgenre.setPlaceholderText("Sub Genre ")

        self.lineEdit_deskripsi = QtWidgets.QLineEdit(self.centralwidget)
        self.lineEdit_deskripsi.setGeometry(QtCore.QRect(150, 240, 200, 30))
        self.lineEdit_deskripsi.setPlaceholderText("Deskripsi")

        # Save Button
        self.pushButton_save = QtWidgets.QPushButton(self.centralwidget)
        self.pushButton_save.setGeometry(QtCore.QRect(180, 280, 140, 30))
        self.pushButton_save.setStyleSheet("background-color: #5cb85c; color: white; border-radius: 5px;")
        self.pushButton_save.setText("Simpan")
        self.pushButton_save.clicked.connect(self.insert_kategori_fiksi)

        MainWindow.setCentralWidget(self.centralwidget)

        self.retranslateUi(MainWindow)
        QtCore.QMetaObject.connectSlotsByName(MainWindow)

    def retranslateUi(self, MainWindow):
        _translate = QtCore.QCoreApplication.translate
        MainWindow.setWindowTitle(_translate("MainWindow", "Tambah Kategori Fiksi"))

    def insert_kategori_fiksi(self):
        id_kategori = self.lineEdit_id.text()
        nama_kategori = self.lineEdit_nama.text()
        judul_buku = self.lineEdit_judul.text()
        sub_genre = self.lineEdit_subgenre.text()
        deskripsi = self.lineEdit_deskripsi.text()

        if id_kategori and nama_kategori and judul_buku and sub_genre and deskripsi:
            kategorifiksi.insert_data(id_kategori, nama_kategori, judul_buku, sub_genre, deskripsi)
            QtWidgets.QMessageBox.information(None, "Success", "Data berhasil ditambahkan!")
            self.lineEdit_id.clear()
            self.lineEdit_nama.clear()
            self.lineEdit_judul.clear()
            self.lineEdit_subgenre.clear()
            self.lineEdit_deskripsi.clear()
        else:
            QtWidgets.QMessageBox.warning(None, "Warning", "Semua field harus diisi!")

if __name__ == "__main__":
    import sys
    app = QtWidgets.QApplication(sys.argv)
    MainWindow = QtWidgets.QMainWindow()
    ui = Ui_MainWindow()
    ui.setupUi(MainWindow)
    MainWindow.show()
    sys.exit(app.exec_())