import sqlite3
from PyQt5 import QtCore, QtGui, QtWidgets

class Ui_MainWindow(object):
    def setupUi(self, MainWindow):
        MainWindow.setObjectName("MainWindow")
        MainWindow.resize(700, 800)
        self.centralwidget = QtWidgets.QWidget(MainWindow)
        self.centralwidget.setObjectName("centralwidget")

        # Styling background
        self.centralwidget.setStyleSheet("background-color: #f4f6f7;")

        # Label: Title
        self.label = QtWidgets.QLabel(self.centralwidget)
        self.label.setGeometry(QtCore.QRect(200, 20, 300, 50))
        font = QtGui.QFont()
        font.setPointSize(18)
        font.setBold(True)
        self.label.setFont(font)
        self.label.setStyleSheet("color: #2c3e50;")
        self.label.setAlignment(QtCore.Qt.AlignCenter)
        self.label.setObjectName("label")

        # Input Fields
        label_style = "color: #34495e; font-size: 12px; font-weight: bold;"
        input_style = """
            QLineEdit {
                background-color: white; 
                border: 1px solid #bdc3c7; 
                border-radius: 5px;
                padding: 5px;
            }
        """
        combo_style = """
            QComboBox {
                background-color: white;
                border: 1px solid #bdc3c7;
                border-radius: 5px;
                padding: 3px;
            }
        """

        self.label_2 = QtWidgets.QLabel(self.centralwidget)
        self.label_2.setGeometry(QtCore.QRect(100, 80, 150, 30))
        self.label_2.setStyleSheet(label_style)
        self.label_2.setObjectName("label_2")
        self.lineEdit = QtWidgets.QLineEdit(self.centralwidget)
        self.lineEdit.setGeometry(QtCore.QRect(300, 80, 300, 30))
        self.lineEdit.setStyleSheet(input_style)
        self.lineEdit.setObjectName("lineEdit")

        self.label_3 = QtWidgets.QLabel(self.centralwidget)
        self.label_3.setGeometry(QtCore.QRect(100, 130, 150, 30))
        self.label_3.setStyleSheet(label_style)
        self.label_3.setObjectName("label_3")
        self.lineEdit_2 = QtWidgets.QLineEdit(self.centralwidget)
        self.lineEdit_2.setGeometry(QtCore.QRect(300, 130, 300, 30))
        self.lineEdit_2.setStyleSheet(input_style)
        self.lineEdit_2.setObjectName("lineEdit_2")

        self.label_4 = QtWidgets.QLabel(self.centralwidget)
        self.label_4.setGeometry(QtCore.QRect(100, 180, 150, 30))
        self.label_4.setStyleSheet(label_style)
        self.label_4.setObjectName("label_4")
        self.lineEdit_3 = QtWidgets.QLineEdit(self.centralwidget)
        self.lineEdit_3.setGeometry(QtCore.QRect(300, 180, 300, 30))
        self.lineEdit_3.setStyleSheet(input_style)
        self.lineEdit_3.setObjectName("lineEdit_3")

        self.label_5 = QtWidgets.QLabel(self.centralwidget)
        self.label_5.setGeometry(QtCore.QRect(100, 230, 150, 30))
        self.label_5.setStyleSheet(label_style)
        self.label_5.setObjectName("label_5")
        self.comboBox = QtWidgets.QComboBox(self.centralwidget)
        self.comboBox.setGeometry(QtCore.QRect(300, 230, 300, 30))
        self.comboBox.setStyleSheet(combo_style)
        self.comboBox.setObjectName("comboBox")
        self.comboBox.addItems(["Fiksi", "Non-Fiksi", "Pendidikan", "Teknologi", "Sains"])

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
        self.pushButton.setGeometry(QtCore.QRect(100, 300, 100, 40))
        self.pushButton.setStyleSheet(button_style)
        self.pushButton.setObjectName("pushButton")

        self.pushButton_3 = QtWidgets.QPushButton(self.centralwidget)
        self.pushButton_3.setGeometry(QtCore.QRect(250, 300, 100, 40))
        self.pushButton_3.setStyleSheet(button_style)
        self.pushButton_3.setObjectName("pushButton_3")

        self.pushButton_2 = QtWidgets.QPushButton(self.centralwidget)
        self.pushButton_2.setGeometry(QtCore.QRect(400, 300, 100, 40))
        self.pushButton_2.setStyleSheet(button_style)
        self.pushButton_2.setObjectName("pushButton_2")

        self.pushButton_4 = QtWidgets.QPushButton(self.centralwidget)
        self.pushButton_4.setGeometry(QtCore.QRect(550, 300, 100, 40))
        self.pushButton_4.setStyleSheet(button_style)
        self.pushButton_4.setObjectName("pushButton_4")

        # Table Section
        self.tableWidget = QtWidgets.QTableWidget(self.centralwidget)
        self.tableWidget.setGeometry(QtCore.QRect(50, 370, 600, 350))
        self.tableWidget.setColumnCount(4)
        self.tableWidget.setHorizontalHeaderLabels(["Judul", "Pengarang", "Tahun", "Kategori"])
        self.tableWidget.setObjectName("tableWidget")

        MainWindow.setCentralWidget(self.centralwidget)
        self.retranslateUi(MainWindow)
        QtCore.QMetaObject.connectSlotsByName(MainWindow)

        # Setup database connection
        self.setup_database()

        # Connect buttons to actions
        self.pushButton.clicked.connect(self.add_book)
        self.pushButton_3.clicked.connect(self.edit_book)
        self.pushButton_2.clicked.connect(self.delete_book)
        self.pushButton_4.clicked.connect(self.view_books)

    def setup_database(self):
        self.connection = sqlite3.connect("books.db")
        self.cursor = self.connection.cursor()
        self.cursor.execute("""
            CREATE TABLE IF NOT EXISTS books (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                title TEXT NOT NULL,
                author TEXT NOT NULL,
                year INTEGER NOT NULL,
                category TEXT NOT NULL
            )
        """)
        self.connection.commit()

    def retranslateUi(self, MainWindow):
        _translate = QtCore.QCoreApplication.translate
        MainWindow.setWindowTitle(_translate("MainWindow", "Manajemen Buku"))
        self.label.setText(_translate("MainWindow", "Manajemen Buku"))
        self.label_2.setText(_translate("MainWindow", "Judul:"))
        self.label_3.setText(_translate("MainWindow", "Pengarang:"))
        self.label_4.setText(_translate("MainWindow", "Tahun Terbit:"))
        self.label_5.setText(_translate("MainWindow", "Kategori:"))
        self.pushButton.setText(_translate("MainWindow", "Tambah"))
        self.pushButton_3.setText(_translate("MainWindow", "Edit"))
        self.pushButton_2.setText(_translate("MainWindow", "Hapus"))
        self.pushButton_4.setText(_translate("MainWindow", "Tampilkan"))

    # Actions
    def add_book(self):
        title = self.lineEdit.text()
        author = self.lineEdit_2.text()
        year = self.lineEdit_3.text()
        category = self.comboBox.currentText()

        if title and author and year.isdigit():
            self.cursor.execute("INSERT INTO books (title, author, year, category) VALUES (?, ?, ?, ?)",
                                (title, author, int(year), category))
            self.connection.commit()
            self.view_books()
        else:
            QtWidgets.QMessageBox.warning(None, "Input Error", "Data tidak valid!")

    def edit_book(self):
        title = self.lineEdit.text()
        author = self.lineEdit_2.text()
        year = self.lineEdit_3.text()
        category = self.comboBox.currentText()

        if title and author and year.isdigit():
            self.cursor.execute("""
                UPDATE books SET author = ?, year = ?, category = ?
                WHERE title = ?
            """, (author, int(year), category, title))
            self.connection.commit()
            self.view_books()
        else:
            QtWidgets.QMessageBox.warning(None, "Input Error", "Data tidak valid!")

    def delete_book(self):
        title = self.lineEdit.text()

        if title:
            self.cursor.execute("DELETE FROM books WHERE title = ?", (title,))
            self.connection.commit()
            self.view_books()
        else:
            QtWidgets.QMessageBox.warning(None, "Input Error", "Judul harus diisi!")

    def view_books(self):
        self.cursor.execute("SELECT title, author, year, category FROM books")
        books = self.cursor.fetchall()
        self.tableWidget.setRowCount(len(books))

        for row_idx, book in enumerate(books):
            for col_idx, value in enumerate(book):
                self.tableWidget.setItem(row_idx, col_idx, QtWidgets.QTableWidgetItem(str(value)))


if __name__ == "__main__":
    import sys
    app = QtWidgets.QApplication(sys.argv)
    MainWindow = QtWidgets.QMainWindow()
    ui = Ui_MainWindow()
    ui.setupUi(MainWindow)
    MainWindow.show()
    sys.exit(app.exec_())
