import sys
from PyQt5 import QtCore, QtGui, QtWidgets
from PyQt5.QtWidgets import QMessageBox
import mysql.connector

from dashboard import Ui_Dashboard as DashboardWindow  # Import Dashboard

# MySQL connection setup
mydb = mysql.connector.connect(
    host="localhost",
    user="root",
    password="",
    database="gui"
)

mycursor = mydb.cursor()

class User:
    @staticmethod
    def login(username, password):
        """Validates the login credentials."""
        sql = "SELECT level FROM users WHERE nama = %s AND PASSWORD = %s"
        val = (username, password)
        mycursor.execute(sql, val)
        level = mycursor.fetchone()
        return level[0] if level else None

class Ui_LoginWindow(object):
    def setupUi(self, LoginWindow):
        LoginWindow.setObjectName("LoginWindow")
        LoginWindow.resize(500, 400)
        self.centralwidget = QtWidgets.QWidget(LoginWindow)
        self.centralwidget.setObjectName("centralwidget")

        # Styling background
        self.centralwidget.setStyleSheet("background-color: #eaf2f8;")

        # LOGIN Label
        self.label = QtWidgets.QLabel(self.centralwidget)
        self.label.setGeometry(QtCore.QRect(180, 40, 150, 50))
        font = QtGui.QFont()
        font.setPointSize(20)
        font.setBold(True)
        self.label.setFont(font)
        self.label.setStyleSheet("color: #2a5d9f;")
        self.label.setAlignment(QtCore.Qt.AlignCenter)
        self.label.setObjectName("label")

        # Nama Label
        self.label_2 = QtWidgets.QLabel(self.centralwidget)
        self.label_2.setGeometry(QtCore.QRect(80, 120, 100, 30))
        font = QtGui.QFont()
        font.setPointSize(12)
        self.label_2.setFont(font)
        self.label_2.setStyleSheet("color: #2a5d9f;")
        self.label_2.setObjectName("label_2")

        # Password Label
        self.label_3 = QtWidgets.QLabel(self.centralwidget)
        self.label_3.setGeometry(QtCore.QRect(80, 170, 100, 30))
        font = QtGui.QFont()
        font.setPointSize(12)
        self.label_3.setFont(font)
        self.label_3.setStyleSheet("color: #2a5d9f;")
        self.label_3.setObjectName("label_3")

        # Nama Input
        self.lineEdit = QtWidgets.QLineEdit(self.centralwidget)
        self.lineEdit.setGeometry(QtCore.QRect(190, 120, 220, 30))
        self.lineEdit.setStyleSheet("background-color: #ffffff; border: 2px solid #2a5d9f; border-radius: 5px;")
        self.lineEdit.setObjectName("lineEdit")

        # Password Input
        self.lineEdit_2 = QtWidgets.QLineEdit(self.centralwidget)
        self.lineEdit_2.setGeometry(QtCore.QRect(190, 170, 220, 30))
        self.lineEdit_2.setStyleSheet("background-color: #ffffff; border: 2px solid #2a5d9f; border-radius: 5px;")
        self.lineEdit_2.setEchoMode(QtWidgets.QLineEdit.Password)
        self.lineEdit_2.setObjectName("lineEdit_2")

        # Login Button
        self.pushButton = QtWidgets.QPushButton(self.centralwidget)
        self.pushButton.setGeometry(QtCore.QRect(200, 240, 100, 40))
        self.pushButton.setStyleSheet(
            "background-color: #2a5d9f; color: #ffffff; font-size: 14px; font-weight: bold; border-radius: 10px;"
        )
        self.pushButton.setObjectName("pushButton")
        self.pushButton.clicked.connect(self.check_login)

        LoginWindow.setCentralWidget(self.centralwidget)
        self.retranslateUi(LoginWindow)
        QtCore.QMetaObject.connectSlotsByName(LoginWindow)

    def retranslateUi(self, LoginWindow):
        _translate = QtCore.QCoreApplication.translate
        LoginWindow.setWindowTitle(_translate("LoginWindow", "Login"))
        self.label.setText(_translate("LoginWindow", "LOGIN"))
        self.label_2.setText(_translate("LoginWindow", "NAMA:"))
        self.label_3.setText(_translate("LoginWindow", "PASSWORD:"))
        self.pushButton.setText(_translate("LoginWindow", "LOGIN"))

    def check_login(self):
        """Called when the login button is clicked."""
        username = self.lineEdit.text()
        password = self.lineEdit_2.text()

        if not username or not password:
            QMessageBox.warning(None, "Input Error", "Please enter both username and password.")
            return

        user_level = User.login(username, password)

        if user_level:
            QMessageBox.information(None, "Login Success", f"Welcome, your level is {user_level}")
            self.open_dashboard()
        else:
            QMessageBox.warning(None, "Login Failed", "Invalid username or password.")

    def open_dashboard(self):
        """Open the Dashboard window."""
        self.dashboard_window = QtWidgets.QMainWindow()
        self.ui = DashboardWindow()
        self.ui.setupUi(self.dashboard_window)
        self.dashboard_window.show()


if __name__ == "__main__":
    app = QtWidgets.QApplication(sys.argv)
    LoginWindow = QtWidgets.QMainWindow()
    ui = Ui_LoginWindow()
    ui.setupUi(LoginWindow)
    LoginWindow.show()
    sys.exit(app.exec_())
