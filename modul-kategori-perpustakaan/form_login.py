from user import User
import dashboard_admin as da
import dashboard_pengunjung as dp
from PyQt5 import QtCore, QtGui, QtWidgets

class Ui_MainWindow(object):
    def setupUi(self, MainWindow):
        MainWindow.setObjectName("MainWindow")
        MainWindow.resize(1280, 720)
        MainWindow.setStyleSheet("background-color: #f0f8ff;")

        self.centralwidget = QtWidgets.QWidget(MainWindow)
        self.centralwidget.setObjectName("centralwidget")

        # Input Username
        self.lineEdit = QtWidgets.QLineEdit(self.centralwidget)
        self.lineEdit.setGeometry(QtCore.QRect(220, 150, 300, 30))
        self.lineEdit.setPlaceholderText("Masukkan username anda")
        self.lineEdit.setStyleSheet("font-size: 14px; padding: 5px;")

        # Input Password
        self.lineEdit_2 = QtWidgets.QLineEdit(self.centralwidget)
        self.lineEdit_2.setGeometry(QtCore.QRect(220, 200, 300, 30))
        self.lineEdit_2.setPlaceholderText("Masukkan password anda")
        self.lineEdit_2.setEchoMode(QtWidgets.QLineEdit.Password)
        self.lineEdit_2.setStyleSheet("font-size: 14px; padding: 5px;")

        # Label Judul
        self.label = QtWidgets.QLabel(self.centralwidget)
        self.label.setGeometry(QtCore.QRect(200, 50, 1000, 50))
        font = QtGui.QFont()
        font.setPointSize(20)
        font.setBold(True)
        self.label.setFont(font)
        self.label.setStyleSheet("color: #2e8b57;")

        # Tombol Login
        self.pushButton = QtWidgets.QPushButton(self.centralwidget)
        self.pushButton.setGeometry(QtCore.QRect(200, 300, 200, 40))
        self.pushButton.setStyleSheet("background-color: #4682b4; color: white; font-size: 16px; font-weight: bold; border-radius: 10px;")
        self.pushButton.setText("Login")
        self.pushButton.clicked.connect(self.login)

        MainWindow.setCentralWidget(self.centralwidget)

        self.retranslateUi(MainWindow)
        QtCore.QMetaObject.connectSlotsByName(MainWindow)

    def retranslateUi(self, MainWindow):
        _translate = QtCore.QCoreApplication.translate
        MainWindow.setWindowTitle(_translate("MainWindow", "Login Form"))
        self.label.setText(_translate("MainWindow", "Sistem Pengkategorian Buku"))

    def openDashboardAdmin(self):
        self.window = QtWidgets.QMainWindow()
        self.ui = da.Ui_MainWindow()
        self.ui.setupUi(self.window)
        self.window.show()

    def openDashboardPengunjung(self):
        self.window = QtWidgets.QMainWindow()
        self.ui = dp.Ui_MainWindow()
        self.ui.setupUi(self.window)
        self.window.show()

    def login(self):
        usernamelogin = self.lineEdit.text()
        passwordlogin = self.lineEdit_2.text()
        try:
            level_login = User.login(usernamelogin, passwordlogin)  # This is where the potential error might occur
            if level_login == "Admin":
                self.openDashboardAdmin()
            elif level_login == "Pengunjung":
                self.openDashboardPengunjung()
            else:
                QtWidgets.QMessageBox.warning(None, "Login Failed", "Invalid username or password.")
        except Exception as e:  # Catch any exception that occurs during login
            QtWidgets.QMessageBox.critical(None, "Error", f"An error occurred during login: {str(e)}")

if __name__ == "__main__":
    import sys
    app = QtWidgets.QApplication(sys.argv)
    MainWindow = QtWidgets.QMainWindow()
    ui = Ui_MainWindow()
    ui.setupUi(MainWindow)
    MainWindow.show()
    sys.exit(app.exec_())