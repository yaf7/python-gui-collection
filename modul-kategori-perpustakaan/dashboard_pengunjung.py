# -*- coding: utf-8 -*-

import select_fiksi as sf
import select_nonfiksi as sn
from PyQt5 import QtCore, QtGui, QtWidgets


class Ui_MainWindow(object):
    def setupUi(self, MainWindow):
        MainWindow.setObjectName("MainWindow")
        MainWindow.resize(650, 700)  # Perbesar jendela
        MainWindow.setStyleSheet("background-color: #e6f7ff;")  # Latar belakang biru muda

        self.centralwidget = QtWidgets.QWidget(MainWindow)
        self.centralwidget.setObjectName("centralwidget")

        # Label Utama
        self.label = QtWidgets.QLabel(self.centralwidget)
        self.label.setGeometry(QtCore.QRect(200, 30, 300, 40))
        font = QtGui.QFont()
        font.setPointSize(16)
        font.setBold(True)
        font.setWeight(75)
        self.label.setFont(font)
        self.label.setObjectName("label")
        self.label.setStyleSheet("color: #004d80;")  # Warna teks biru tua

        # Tombol Kategori Fiksi
        self.pushButton = QtWidgets.QPushButton(self.centralwidget)
        self.pushButton.setGeometry(QtCore.QRect(225, 150, 200, 60))
        self.pushButton.setObjectName("pushButton")
        self.pushButton.setStyleSheet(
            """
            QPushButton {
                background-color: #80bfff;
                color: white;
                font-size: 14px;
                font-weight: bold;
                border-radius: 10px;
            }
            QPushButton:hover {
                background-color: #99ccff;
            }
            """
        )

        # Tombol Kategori Nonfiksi
        self.pushButton_2 = QtWidgets.QPushButton(self.centralwidget)
        self.pushButton_2.setGeometry(QtCore.QRect(225, 250, 200, 60))
        self.pushButton_2.setObjectName("pushButton_2")
        self.pushButton_2.setStyleSheet(
            """
            QPushButton {
                background-color: #ff6666;
                color: white;
                font-size: 14px;
                font-weight: bold;
                border-radius: 10px;
            }
            QPushButton:hover {
                background-color: #ff8080;
            }
            """
        )

        MainWindow.setCentralWidget(self.centralwidget)
        self.menubar = QtWidgets.QMenuBar(MainWindow)
        self.menubar.setGeometry(QtCore.QRect(0, 0, 650, 22))
        self.menubar.setObjectName("menubar")
        MainWindow.setMenuBar(self.menubar)
        self.statusbar = QtWidgets.QStatusBar(MainWindow)
        self.statusbar.setObjectName("statusbar")
        MainWindow.setStatusBar(self.statusbar)

        self.retranslateUi(MainWindow)
        QtCore.QMetaObject.connectSlotsByName(MainWindow)

        # Aksi Tombol
        self.pushButton.clicked.connect(self.openSelectData)
        self.pushButton_2.clicked.connect(self.openSelectData2)

    def retranslateUi(self, MainWindow):
        _translate = QtCore.QCoreApplication.translate
        MainWindow.setWindowTitle(_translate("MainWindow", "Dashboard Pengunjung"))
        self.label.setText(_translate("MainWindow", "Dashboard Pengunjung"))
        self.pushButton.setText(_translate("MainWindow", "Kategori Fiksi"))
        self.pushButton_2.setText(_translate("MainWindow", "Kategori Nonfiksi"))

    def openSelectData(self):
        self.window = QtWidgets.QMainWindow()
        self.ui = sf.Ui_MainWindow()
        self.ui.setupUi(self.window)
        self.window.show()

    def openSelectData2(self):
        self.window = QtWidgets.QMainWindow()
        self.ui = sn.Ui_MainWindow()
        self.ui.setupUi(self.window)
        self.window.show()


if __name__ == "__main__":
    import sys
    app = QtWidgets.QApplication(sys.argv)
    MainWindow = QtWidgets.QMainWindow()
    ui = Ui_MainWindow()
    ui.setupUi(MainWindow)
    MainWindow.show()
    sys.exit(app.exec_())
