# -*- coding: utf-8 -*-

from PyQt5 import QtCore, QtGui, QtWidgets
from manajemenbuku import Ui_MainWindow as ManajemenBukuWindow  # Import kelas dari manajemenbuku.py
from manajemenkategori import Ui_MainWindow as ManajemenKategoriWindow  # Import kelas dari manajemenkategori.py
from pilihkategori import Ui_MainWindow as PilihKategoriWindow  # Import kelas dari pilihkategori.py
from laporan import Ui_MainWindow as LaporanWindow  # Import kelas dari laporan.py

class Ui_Dashboard(object):
    def setupUi(self, MainWindow):
        MainWindow.setObjectName("MainWindow")
        MainWindow.resize(600, 500)
        self.centralwidget = QtWidgets.QWidget(MainWindow)
        self.centralwidget.setObjectName("centralwidget")

        # Styling background
        self.centralwidget.setStyleSheet("background-color: #f8f9fa;")

        # Dashboard Label
        self.label = QtWidgets.QLabel(self.centralwidget)
        self.label.setGeometry(QtCore.QRect(200, 40, 200, 50))
        font = QtGui.QFont()
        font.setPointSize(18)
        font.setBold(True)
        self.label.setFont(font)
        self.label.setStyleSheet("color: #34495e;")
        self.label.setAlignment(QtCore.Qt.AlignCenter)
        self.label.setObjectName("label")

        # Top and Bottom Lines
        self.line = QtWidgets.QFrame(self.centralwidget)
        self.line.setGeometry(QtCore.QRect(150, 100, 300, 2))
        self.line.setFrameShape(QtWidgets.QFrame.HLine)
        self.line.setFrameShadow(QtWidgets.QFrame.Sunken)
        self.line.setStyleSheet("background-color: #2c3e50;")

        self.line_3 = QtWidgets.QFrame(self.centralwidget)
        self.line_3.setGeometry(QtCore.QRect(150, 370, 300, 2))
        self.line_3.setFrameShape(QtWidgets.QFrame.HLine)
        self.line_3.setFrameShadow(QtWidgets.QFrame.Sunken)
        self.line_3.setStyleSheet("background-color: #2c3e50;")

        # Buttons
        button_style = """
            QPushButton {
                background-color: #2ecc71; 
                color: white; 
                font-size: 14px; 
                font-weight: bold; 
                border-radius: 10px;
                height: 40px;
            }
            QPushButton:hover {
                background-color: #27ae60;
            }
        """

        self.pushButton = QtWidgets.QPushButton(self.centralwidget)
        self.pushButton.setGeometry(QtCore.QRect(200, 120, 200, 40))
        self.pushButton.setStyleSheet(button_style)
        self.pushButton.setObjectName("pushButton")

        self.pushButton_2 = QtWidgets.QPushButton(self.centralwidget)
        self.pushButton_2.setGeometry(QtCore.QRect(200, 180, 200, 40))
        self.pushButton_2.setStyleSheet(button_style)
        self.pushButton_2.setObjectName("pushButton_2")

        self.pushButton_3 = QtWidgets.QPushButton(self.centralwidget)
        self.pushButton_3.setGeometry(QtCore.QRect(200, 240, 200, 40))
        self.pushButton_3.setStyleSheet(button_style)
        self.pushButton_3.setObjectName("pushButton_3")

        self.pushButton_4 = QtWidgets.QPushButton(self.centralwidget)
        self.pushButton_4.setGeometry(QtCore.QRect(200, 300, 200, 40))
        self.pushButton_4.setStyleSheet(button_style)
        self.pushButton_4.setObjectName("pushButton_4")

        MainWindow.setCentralWidget(self.centralwidget)
        self.menubar = QtWidgets.QMenuBar(MainWindow)
        self.menubar.setGeometry(QtCore.QRect(0, 0, 600, 22))
        self.menubar.setObjectName("menubar")
        MainWindow.setMenuBar(self.menubar)
        self.statusbar = QtWidgets.QStatusBar(MainWindow)
        self.statusbar.setObjectName("statusbar")
        MainWindow.setStatusBar(self.statusbar)

        self.retranslateUi(MainWindow)
        QtCore.QMetaObject.connectSlotsByName(MainWindow)

        # Connect button actions
        self.pushButton.clicked.connect(self.open_kelola_buku)
        self.pushButton_2.clicked.connect(self.open_kelola_kategori)  # Connect Kelola Kategori button
        self.pushButton_3.clicked.connect(self.open_pengelompokan_buku)  # Connect Pengelompokan Buku button
        self.pushButton_4.clicked.connect(self.open_laporan)  # Connect Laporan button

    def retranslateUi(self, MainWindow):
        _translate = QtCore.QCoreApplication.translate
        MainWindow.setWindowTitle(_translate("MainWindow", "Dashboard"))
        self.label.setText(_translate("MainWindow", "Dashboard"))
        self.pushButton.setText(_translate("MainWindow", "Kelola Buku"))
        self.pushButton_2.setText(_translate("MainWindow", "Kelola Kategori"))
        self.pushButton_3.setText(_translate("MainWindow", "Pengelompokan Buku"))
        self.pushButton_4.setText(_translate("MainWindow", "Laporan"))

    def open_kelola_buku(self):
        """Open the Kelola Buku window."""
        self.window = QtWidgets.QMainWindow()
        self.ui = ManajemenBukuWindow()
        self.ui.setupUi(self.window)
        self.window.show()

    def open_kelola_kategori(self):
        """Open the Kelola Kategori window."""
        self.window = QtWidgets.QMainWindow()
        self.ui = ManajemenKategoriWindow()  # This opens the manajemenkategori.py window
        self.ui.setupUi(self.window)
        self.window.show()

    def open_pengelompokan_buku(self):
        """Open the Pilih Kategori window."""
        self.window = QtWidgets.QMainWindow()
        self.ui = PilihKategoriWindow()  # This opens the pilihkategori.py window
        self.ui.setupUi(self.window)
        self.window.show()

    def open_laporan(self):
        """Open the Laporan window."""
        self.window = QtWidgets.QMainWindow()
        self.ui = LaporanWindow()  # This opens the laporan.py window
        self.ui.setupUi(self.window)
        self.window.show()


if __name__ == "__main__":
    import sys
    app = QtWidgets.QApplication(sys.argv)
    MainWindow = QtWidgets.QMainWindow()
    ui = Ui_Dashboard()
    ui.setupUi(MainWindow)
    MainWindow.show()
    sys.exit(app.exec_())
