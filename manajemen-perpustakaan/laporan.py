from PyQt5 import QtCore, QtGui, QtWidgets
import mysql.connector


class ReportTableWindow(QtWidgets.QMainWindow):
    def __init__(self, parent=None):
        super(ReportTableWindow, self).__init__(parent)
        self.setWindowTitle("Tabel Laporan")
        self.setGeometry(100, 100, 600, 400)
        self.centralwidget = QtWidgets.QWidget(self)
        self.setCentralWidget(self.centralwidget)

        self.tableWidget = QtWidgets.QTableWidget(self.centralwidget)
        self.tableWidget.setGeometry(QtCore.QRect(10, 10, 580, 380))
        self.tableWidget.setColumnCount(2)
        self.tableWidget.setHorizontalHeaderLabels(["ID", "Nama Buku"])
        self.load_data()

    def load_data(self):
        conn = mysql.connector.connect(
            host="localhost",  # Ganti dengan host MySQL Anda
            user="root",       # Ganti dengan user MySQL Anda
            password="",       # Ganti dengan password MySQL Anda
            database="gui"  # Ganti dengan nama database Anda
        )
        cursor = conn.cursor()
        cursor.execute("SELECT * FROM kategori")  # Query data dari tabel kategori
        rows = cursor.fetchall()
        self.tableWidget.setRowCount(len(rows))

        for row_num, row_data in enumerate(rows):
            for col_num, col_data in enumerate(row_data):
                self.tableWidget.setItem(row_num, col_num, QtWidgets.QTableWidgetItem(str(col_data)))
        conn.close()


class Ui_MainWindow(object):
    def setupUi(self, MainWindow):
        MainWindow.setObjectName("MainWindow")
        MainWindow.resize(800, 600)
        self.centralwidget = QtWidgets.QWidget(MainWindow)
        self.centralwidget.setObjectName("centralwidget")
        self.centralwidget.setStyleSheet("background-color: #f8f9fa;")

        self.label = QtWidgets.QLabel(self.centralwidget)
        self.label.setGeometry(QtCore.QRect(250, 50, 300, 50))
        font = QtGui.QFont()
        font.setPointSize(18)
        font.setBold(True)
        self.label.setFont(font)
        self.label.setAlignment(QtCore.Qt.AlignCenter)
        self.label.setStyleSheet("color: #2c3e50;")
        self.label.setObjectName("label")

        self.line = QtWidgets.QFrame(self.centralwidget)
        self.line.setGeometry(QtCore.QRect(200, 110, 400, 2))
        self.line.setFrameShape(QtWidgets.QFrame.HLine)
        self.line.setFrameShadow(QtWidgets.QFrame.Sunken)
        self.line.setStyleSheet("background-color: #34495e;")
        self.line.setObjectName("line")

        self.label_6 = QtWidgets.QLabel(self.centralwidget)
        self.label_6.setGeometry(QtCore.QRect(210, 130, 380, 40))
        font = QtGui.QFont()
        font.setPointSize(12)
        font.setBold(True)
        self.label_6.setFont(font)
        self.label_6.setAlignment(QtCore.Qt.AlignCenter)
        self.label_6.setStyleSheet("color: #34495e;")
        self.label_6.setObjectName("label_6")

        self.pushButton_4 = QtWidgets.QPushButton(self.centralwidget)
        self.pushButton_4.setGeometry(QtCore.QRect(240, 220, 150, 40))
        self.pushButton_4.setStyleSheet("""
            QPushButton {
                background-color: #3498db;
                color: white;
                font-weight: bold;
                border-radius: 10px;
            }
            QPushButton:hover {
                background-color: #2980b9;
            }
        """)
        self.pushButton_4.setObjectName("pushButton_4")

        self.pushButton_5 = QtWidgets.QPushButton(self.centralwidget)
        self.pushButton_5.setGeometry(QtCore.QRect(410, 220, 150, 40))
        self.pushButton_5.setStyleSheet("""
            QPushButton {
                background-color: #2ecc71;
                color: white;
                font-weight: bold;
                border-radius: 10px;
            }
            QPushButton:hover {
                background-color: #27ae60;
            }
        """)
        self.pushButton_5.setObjectName("pushButton_5")

        MainWindow.setCentralWidget(self.centralwidget)

        self.retranslateUi(MainWindow)
        QtCore.QMetaObject.connectSlotsByName(MainWindow)

        self.pushButton_4.clicked.connect(self.show_report_table)

    def retranslateUi(self, MainWindow):
        _translate = QtCore.QCoreApplication.translate
        MainWindow.setWindowTitle(_translate("MainWindow", "Laporan"))
        self.label.setText(_translate("MainWindow", "LAPORAN"))
        self.label_6.setText(_translate("MainWindow", "DAFTAR BUKU BERDASARKAN KATEGORI"))
        self.pushButton_4.setText(_translate("MainWindow", "TABEL LAPORAN"))
        self.pushButton_5.setText(_translate("MainWindow", "CETAK LAPORAN"))

    def show_report_table(self):
        self.report_window = ReportTableWindow()
        self.report_window.show()


if __name__ == "__main__":
    import sys
    app = QtWidgets.QApplication(sys.argv)
    MainWindow = QtWidgets.QMainWindow()
    ui = Ui_MainWindow()
    ui.setupUi(MainWindow)
    MainWindow.show()
    sys.exit(app.exec_())
