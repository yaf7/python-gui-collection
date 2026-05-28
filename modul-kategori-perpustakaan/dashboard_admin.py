# -*- coding: utf-8 -*-

import kategori_fiksi as kf
import kategori_nonfiksi as kn
from PyQt5 import QtCore, QtGui, QtWidgets


class Ui_MainWindow(object):
    def setupUi(self, MainWindow):
        MainWindow.setObjectName("MainWindow")
        MainWindow.resize(600, 700)  # Perbesar jendela
        MainWindow.setStyleSheet("background-color: #f5f5f5;")  # Warna latar belakang

        self.centralwidget = QtWidgets.QWidget(MainWindow)
        self.centralwidget.setObjectName("centralwidget")

        # Label Dashboard
        self.label = QtWidgets.QLabel(self.centralwidget)
        self.label.setGeometry(QtCore.QRect(200, 30, 250, 40))
        font = QtGui.QFont()
        font.setPointSize(16)
        font.setBold(True)
        font.setWeight(75)
        self.label.setFont(font)
        self.label.setObjectName("label")
        self.label.setStyleSheet("color: #2e8b57;")  # Warna teks

        # Tombol Kategori Fiksi
        self.pushButton = QtWidgets.QPushButton(self.centralwidget)
        self.pushButton.setGeometry(QtCore.QRect(100, 120, 200, 60))
        self.pushButton.setObjectName("pushButton")
        self.pushButton.setStyleSheet(
            """
            QPushButton {
                background-color: #4682b4;
                color: white;
                font-size: 14px;
                font-weight: bold;
                border-radius: 10px;
            }
            QPushButton:hover {
                background-color: #5a9bd4;
            }
            """
        )

        # Tombol Kategori Nonfiksi
        self.pushButton_2 = QtWidgets.QPushButton(self.centralwidget)
        self.pushButton_2.setGeometry(QtCore.QRect(100, 220, 200, 60))
        self.pushButton_2.setObjectName("pushButton_2")
        self.pushButton_2.setStyleSheet(
            """
            QPushButton {
                background-color: #8b0000;
                color: white;
                font-size: 14px;
                font-weight: bold;
                border-radius: 10px;
            }
            QPushButton:hover {
                background-color: #a52a2a;
            }
            """
        )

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

        # Aksi tombol
        self.pushButton.clicked.connect(self.openKategoriFiksi)
        self.pushButton_2.clicked.connect(self.openKategoriNonfiksi)

    def retranslateUi(self, MainWindow):
        _translate = QtCore.QCoreApplication.translate
        MainWindow.setWindowTitle(_translate("MainWindow", "Dashboard Admin"))
        self.label.setText(_translate("MainWindow", "Dashboard Admin"))
        self.pushButton.setText(_translate("MainWindow", "Kategori Fiksi"))
        self.pushButton_2.setText(_translate("MainWindow", "Kategori Nonfiksi"))

    def openKategoriFiksi(self):
        self.window = QtWidgets.QMainWindow()
        self.ui = kf.Ui_MainWindow()
        self.ui.setupUi(self.window)
        self.window.show()

    def openKategoriNonfiksi(self):
        self.window = QtWidgets.QMainWindow()
        self.ui = kn.Ui_MainWindow()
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
