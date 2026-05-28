import form_insert_kategori_nonfiksi as fi
import form_edit_kategori_nonfiksi as fe
import form_delete_kategori_nonfiksi as fd
import select_nonfiksi as sf
from PyQt5 import QtCore, QtGui, QtWidgets

class Ui_MainWindow(object):
    def setupUi(self, MainWindow):
        MainWindow.setObjectName("MainWindow")
        MainWindow.resize(1280, 720)
        self.centralwidget = QtWidgets.QWidget(MainWindow)
        self.centralwidget.setObjectName("centralwidget")

        # Title
        self.label = QtWidgets.QLabel(self.centralwidget)
        self.label.setGeometry(QtCore.QRect(250, 30, 300, 40))
        font = QtGui.QFont()
        font.setPointSize(16)
        font.setBold(True)
        self.label.setFont(font)
        self.label.setStyleSheet("color: #333333;")
        self.label.setAlignment(QtCore.Qt.AlignCenter)
        self.label.setObjectName("label")

        # INSERT Button
        self.pushButton = QtWidgets.QPushButton(self.centralwidget)
        self.pushButton.setGeometry(QtCore.QRect(150, 100, 200, 60))
        self.pushButton.setStyleSheet("background-color: #5cb85c; color: white; font-weight: bold; border: none; padding: 10px; border-radius: 10px;")
        self.pushButton.setObjectName("pushButton")

        # UPDATE Button
        self.pushButton_3 = QtWidgets.QPushButton(self.centralwidget)
        self.pushButton_3.setGeometry(QtCore.QRect(450, 100, 200, 60))
        self.pushButton_3.setStyleSheet("background-color: #f0ad4e; color: white; font-weight: bold; border: none; padding: 10px; border-radius: 10px;")
        self.pushButton_3.setObjectName("pushButton_3")

        # DELETE Button
        self.pushButton_2 = QtWidgets.QPushButton(self.centralwidget)
        self.pushButton_2.setGeometry(QtCore.QRect(150, 200, 200, 60))
        self.pushButton_2.setStyleSheet("background-color: #d9534f; color: white; font-weight: bold; border: none; padding: 10px; border-radius: 10px;")
        self.pushButton_2.setObjectName("pushButton_2")

        # VIEW Button
        self.pushButton_4 = QtWidgets.QPushButton(self.centralwidget)
        self.pushButton_4.setGeometry(QtCore.QRect(450, 200, 200, 60))
        self.pushButton_4.setStyleSheet("background-color: #0275d8; color: white; font-weight: bold; border: none; padding: 10px; border-radius: 10px;")
        self.pushButton_4.setObjectName("pushButton_4")

        MainWindow.setCentralWidget(self.centralwidget)
        self.menubar = QtWidgets.QMenuBar(MainWindow)
        self.menubar.setGeometry(QtCore.QRect(0, 0, 800, 22))
        self.menubar.setObjectName("menubar")
        MainWindow.setMenuBar(self.menubar)
        self.statusbar = QtWidgets.QStatusBar(MainWindow)
        self.statusbar.setObjectName("statusbar")
        MainWindow.setStatusBar(self.statusbar)

        self.retranslateUi(MainWindow)
        QtCore.QMetaObject.connectSlotsByName(MainWindow)

        # Button Actions
        self.pushButton.clicked.connect(self.openInsertData)
        self.pushButton_3.clicked.connect(self.openUpdatedata)
        self.pushButton_2.clicked.connect(self.openDeleteData)
        self.pushButton_4.clicked.connect(self.openSelectData)

    def retranslateUi(self, MainWindow):
        _translate = QtCore.QCoreApplication.translate
        MainWindow.setWindowTitle(_translate("MainWindow", "Kategori NonFiksi"))
        self.label.setText(_translate("MainWindow", "KATEGORI NONFIKSI"))
        self.pushButton.setText(_translate("MainWindow", "INSERT KATEGORI NONFIKSI"))
        self.pushButton_3.setText(_translate("MainWindow", "UPDATE KATEGORI NONFIKSI"))
        self.pushButton_2.setText(_translate("MainWindow", "DELETE KATEGORI NONFIKSI"))
        self.pushButton_4.setText(_translate("MainWindow", "LIHAT KATEGORI NONFIKSI"))

    def openInsertData(self):
        self.window = QtWidgets.QMainWindow()
        self.ui = fi.Ui_MainWindow()
        self.ui.setupUi(self.window)
        self.window.show()

    def openUpdatedata(self):
        self.window = QtWidgets.QMainWindow()
        self.ui = fe.Ui_MainWindow()
        self.ui.setupUi(self.window)
        self.window.show()

    def openDeleteData(self):
        self.window = QtWidgets.QMainWindow()
        self.ui = fd.Ui_MainWindow()
        self.ui.setupUi(self.window)
        self.window.show()

    def openSelectData(self):
        self.window = QtWidgets.QMainWindow()
        self.ui = sf.Ui_MainWindow()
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