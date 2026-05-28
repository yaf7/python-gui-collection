from kategori_buku import kategorinonfiksi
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

        self.lineEdit_bidang = QtWidgets.QLineEdit(self.centralwidget)
        self.lineEdit_bidang.setGeometry(QtCore.QRect(150, 200, 200, 30))
        self.lineEdit_bidang.setPlaceholderText("Bidang")

        self.lineEdit_deskripsi = QtWidgets.QLineEdit(self.centralwidget)
        self.lineEdit_deskripsi.setGeometry(QtCore.QRect(150, 240, 200, 30))
        self.lineEdit_deskripsi.setPlaceholderText("Deskripsi")

        # Update Button
        self.pushButton_update = QtWidgets.QPushButton(self.centralwidget)
        self.pushButton_update.setGeometry(QtCore.QRect(180, 280, 140, 30))
        self.pushButton_update.setStyleSheet("background-color: #0275d8; color: white; border-radius: 5px;")
        self.pushButton_update.setText("Update")
        self.pushButton_update.clicked.connect(self.update_kategori_nonfiksi)

        MainWindow.setCentralWidget(self.centralwidget)

        self.retranslateUi(MainWindow)
        QtCore.QMetaObject.connectSlotsByName(MainWindow)

    def retranslateUi(self, MainWindow):
        _translate = QtCore.QCoreApplication.translate
        MainWindow.setWindowTitle(_translate("MainWindow", "Edit Kategori NonFiksi"))

    def update_kategori_nonfiksi(self):
        id_kategori = self.lineEdit_id.text()
        nama_kategori = self.lineEdit_nama.text()
        judul_buku = self.lineEdit_judul.text()
        bidang = self.lineEdit_bidang.text()
        deskripsi = self.lineEdit_deskripsi.text()

        if id_kategori and nama_kategori and judul_buku and bidang and deskripsi:
            kategorinonfiksi.update_data(nama_kategori,judul_buku, bidang, deskripsi, id_kategori)
            QtWidgets.QMessageBox.information(None, "Success", "Data berhasil diperbarui!")
            self.lineEdit_id.clear()
            self.lineEdit_nama.clear()
            self.lineEdit_judul.clear()
            self.lineEdit_bidang.clear()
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