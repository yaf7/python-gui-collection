from PyQt5 import QtCore, QtGui, QtWidgets
import sqlite3


class Ui_MainWindow(object):
    def setupUi(self, MainWindow):
        MainWindow.setObjectName("MainWindow")
        MainWindow.resize(800, 600)
        self.centralwidget = QtWidgets.QWidget(MainWindow)
        self.centralwidget.setObjectName("centralwidget")
        self.centralwidget.setStyleSheet("background-color: #f4f6f9;")

        # Title Label
        self.label = QtWidgets.QLabel(self.centralwidget)
        self.label.setGeometry(QtCore.QRect(200, 50, 400, 50))
        font = QtGui.QFont()
        font.setPointSize(20)
        font.setBold(True)
        self.label.setFont(font)
        self.label.setAlignment(QtCore.Qt.AlignCenter)
        self.label.setStyleSheet("color: #34495e;")
        self.label.setObjectName("label")

        # Horizontal Line (Under Title)
        self.line = QtWidgets.QFrame(self.centralwidget)
        self.line.setGeometry(QtCore.QRect(200, 100, 400, 2))
        self.line.setFrameShape(QtWidgets.QFrame.HLine)
        self.line.setFrameShadow(QtWidgets.QFrame.Sunken)
        self.line.setStyleSheet("background-color: #2c3e50;")

        # Label "Nama Kategori"
        self.label_2 = QtWidgets.QLabel(self.centralwidget)
        self.label_2.setGeometry(QtCore.QRect(200, 150, 120, 30))
        font = QtGui.QFont()
        font.setPointSize(12)
        self.label_2.setFont(font)
        self.label_2.setAlignment(QtCore.Qt.AlignLeft)
        self.label_2.setStyleSheet("color: #2c3e50;")
        self.label_2.setObjectName("label_2")

        # Input Field for "Nama Kategori"
        self.lineEdit = QtWidgets.QLineEdit(self.centralwidget)
        self.lineEdit.setGeometry(QtCore.QRect(330, 150, 250, 30))
        self.lineEdit.setStyleSheet("""QLineEdit { background-color: white; border: 1px solid #bdc3c7; border-radius: 5px; padding: 5px; } QLineEdit:hover { border-color: #2980b9; }""")
        self.lineEdit.setObjectName("lineEdit")

        # Buttons: Tambah, Edit, Hapus
        self.pushButton = QtWidgets.QPushButton(self.centralwidget)
        self.pushButton.setGeometry(QtCore.QRect(200, 200, 90, 40))
        self.pushButton.setStyleSheet("""QPushButton { background-color: #27ae60; color: white; font-weight: bold; border-radius: 10px; } QPushButton:hover { background-color: #229954; }""")
        self.pushButton.setObjectName("pushButton")

        self.pushButton_3 = QtWidgets.QPushButton(self.centralwidget)
        self.pushButton_3.setGeometry(QtCore.QRect(310, 200, 90, 40))
        self.pushButton_3.setStyleSheet("""QPushButton { background-color: #f1c40f; color: white; font-weight: bold; border-radius: 10px; } QPushButton:hover { background-color: #d4ac0d; }""")
        self.pushButton_3.setObjectName("pushButton_3")

        self.pushButton_2 = QtWidgets.QPushButton(self.centralwidget)
        self.pushButton_2.setGeometry(QtCore.QRect(420, 200, 90, 40))
        self.pushButton_2.setStyleSheet("""QPushButton { background-color: #e74c3c; color: white; font-weight: bold; border-radius: 10px; } QPushButton:hover { background-color: #c0392b; }""")
        self.pushButton_2.setObjectName("pushButton_2")

        # Label "Daftar Kategori"
        self.label_6 = QtWidgets.QLabel(self.centralwidget)
        self.label_6.setGeometry(QtCore.QRect(200, 280, 300, 30))
        font = QtGui.QFont()
        font.setPointSize(12)
        font.setBold(True)
        self.label_6.setFont(font)
        self.label_6.setAlignment(QtCore.Qt.AlignLeft)
        self.label_6.setStyleSheet("color: #34495e;")
        self.label_6.setObjectName("label_6")

        # Button "Tabel Kategori"
        self.pushButton_4 = QtWidgets.QPushButton(self.centralwidget)
        self.pushButton_4.setGeometry(QtCore.QRect(200, 320, 150, 40))
        self.pushButton_4.setStyleSheet("""QPushButton { background-color: #3498db; color: white; font-weight: bold; border-radius: 10px; } QPushButton:hover { background-color: #2980b9; }""")
        self.pushButton_4.setObjectName("pushButton_4")

        # Horizontal Line (Below Buttons)
        self.line_3 = QtWidgets.QFrame(self.centralwidget)
        self.line_3.setGeometry(QtCore.QRect(200, 370, 400, 2))
        self.line_3.setFrameShape(QtWidgets.QFrame.HLine)
        self.line_3.setFrameShadow(QtWidgets.QFrame.Sunken)
        self.line_3.setStyleSheet("background-color: #2c3e50;")

        # Table for Displaying Categories
        self.tableWidget = QtWidgets.QTableWidget(self.centralwidget)
        self.tableWidget.setGeometry(QtCore.QRect(200, 380, 400, 150))
        self.tableWidget.setColumnCount(2)
        self.tableWidget.setHorizontalHeaderLabels(["ID", "Nama Kategori"])
        self.tableWidget.setObjectName("tableWidget")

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

        # Connect Buttons to Functions
        self.setup_database()
        self.pushButton.clicked.connect(self.add_category)
        self.pushButton_3.clicked.connect(self.edit_category)
        self.pushButton_2.clicked.connect(self.delete_category)
        self.pushButton_4.clicked.connect(self.show_categories)

    def retranslateUi(self, MainWindow):
        _translate = QtCore.QCoreApplication.translate
        MainWindow.setWindowTitle(_translate("MainWindow", "Manajemen Kategori"))
        self.label.setText(_translate("MainWindow", "Manajemen Kategori"))
        self.label_2.setText(_translate("MainWindow", "Nama Kategori :"))
        self.pushButton.setText(_translate("MainWindow", "TAMBAH"))
        self.pushButton_3.setText(_translate("MainWindow", "EDIT"))
        self.pushButton_2.setText(_translate("MainWindow", "HAPUS"))
        self.label_6.setText(_translate("MainWindow", "Daftar Kategori"))
        self.pushButton_4.setText(_translate("MainWindow", "TABEL KATEGORI"))

    def setup_database(self):
        """Initialize SQLite database."""
        self.conn = sqlite3.connect("kategori.db")
        self.cursor = self.conn.cursor()
        self.cursor.execute("""CREATE TABLE IF NOT EXISTS kategori (id INTEGER PRIMARY KEY AUTOINCREMENT, nama TEXT NOT NULL)""")
        self.conn.commit()

    def add_category(self):
        """Add a new category."""
        nama = self.lineEdit.text()
        if nama:
            self.cursor.execute("INSERT INTO kategori (nama) VALUES (?)", (nama,))
            self.conn.commit()
            QtWidgets.QMessageBox.information(None, "Sukses", f"Kategori '{nama}' berhasil ditambahkan.")
            self.show_categories()

    def edit_category(self):
        """Edit an existing category."""
        nama = self.lineEdit.text()
        if nama:
            self.cursor.execute("UPDATE kategori SET nama = ? WHERE id = 1", (nama,))
            self.conn.commit()
            QtWidgets.QMessageBox.information(None, "Sukses", f"Kategori '{nama}' berhasil diubah.")
            self.show_categories()

    def delete_category(self):
        """Delete a category."""
        nama = self.lineEdit.text()
        if nama:
            self.cursor.execute("DELETE FROM kategori WHERE nama = ?", (nama,))
            self.conn.commit()
            QtWidgets.QMessageBox.information(None, "Sukses", f"Kategori '{nama}' berhasil dihapus.")
            self.show_categories()

    def show_categories(self):
        """Show all categories in the table."""
        self.cursor.execute("SELECT * FROM kategori")
        categories = self.cursor.fetchall()
        self.tableWidget.setRowCount(0)  # Clear the table
        for row_num, category in enumerate(categories):
            self.tableWidget.insertRow(row_num)
            self.tableWidget.setItem(row_num, 0, QtWidgets.QTableWidgetItem(str(category[0])))
            self.tableWidget.setItem(row_num, 1, QtWidgets.QTableWidgetItem(category[1]))

if __name__ == "__main__":
    import sys
    app = QtWidgets.QApplication(sys.argv)
    MainWindow = QtWidgets.QMainWindow()
    ui = Ui_MainWindow()
    ui.setupUi(MainWindow)
    MainWindow.show()
    sys.exit(app.exec_())
