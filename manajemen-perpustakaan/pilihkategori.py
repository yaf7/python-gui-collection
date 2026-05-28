from PyQt5 import QtCore, QtGui, QtWidgets

class Ui_MainWindow(object):
    def setupUi(self, MainWindow):
        MainWindow.setObjectName("MainWindow")
        MainWindow.resize(800, 600)
        self.centralwidget = QtWidgets.QWidget(MainWindow)
        self.centralwidget.setObjectName("centralwidget")

        # Background color
        self.centralwidget.setStyleSheet("background-color: #f7f9fc;")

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
        self.line.setStyleSheet("background-color: #34495e;")

        # Label "Pilih Kategori"
        self.label_2 = QtWidgets.QLabel(self.centralwidget)
        self.label_2.setGeometry(QtCore.QRect(200, 150, 150, 30))
        font = QtGui.QFont()
        font.setPointSize(12)
        self.label_2.setFont(font)
        self.label_2.setAlignment(QtCore.Qt.AlignLeft)
        self.label_2.setStyleSheet("color: #2c3e50;")
        self.label_2.setObjectName("label_2")

        # ComboBox
        self.comboBox = QtWidgets.QComboBox(self.centralwidget)
        self.comboBox.setGeometry(QtCore.QRect(350, 150, 200, 30))
        self.comboBox.setStyleSheet("""
            QComboBox {
                background-color: white;
                border: 1px solid #bdc3c7;
                border-radius: 5px;
                padding: 5px;
            }
            QComboBox:hover {
                border-color: #2980b9;
            }
        """)
        self.comboBox.setObjectName("comboBox")

        # Adding categories to ComboBox
        categories = ["Fiksi", "Non-Fiksi", "Pendidikan", "Teknologi", "Sains"]
        self.comboBox.addItems(categories)

        # Horizontal Line (Below ComboBox)
        self.line_2 = QtWidgets.QFrame(self.centralwidget)
        self.line_2.setGeometry(QtCore.QRect(200, 200, 400, 2))
        self.line_2.setFrameShape(QtWidgets.QFrame.HLine)
        self.line_2.setFrameShadow(QtWidgets.QFrame.Sunken)
        self.line_2.setStyleSheet("background-color: #34495e;")

        # Label "Daftar Buku Dalam Kategori"
        self.label_6 = QtWidgets.QLabel(self.centralwidget)
        self.label_6.setGeometry(QtCore.QRect(250, 220, 300, 30))
        font = QtGui.QFont()
        font.setPointSize(14)
        font.setBold(True)
        self.label_6.setFont(font)
        self.label_6.setAlignment(QtCore.Qt.AlignCenter)
        self.label_6.setStyleSheet("color: #34495e;")
        self.label_6.setObjectName("label_6")

        # Button "Tabel Buku"
        self.pushButton_4 = QtWidgets.QPushButton(self.centralwidget)
        self.pushButton_4.setGeometry(QtCore.QRect(300, 270, 200, 40))
        self.pushButton_4.setStyleSheet("""
            QPushButton {
                background-color: #3498db;
                color: white;
                font-size: 14px;
                font-weight: bold;
                border-radius: 10px;
            }
            QPushButton:hover {
                background-color: #2980b9;
            }
        """)
        self.pushButton_4.setObjectName("pushButton_4")

        # Table to show books
        self.tableWidget = QtWidgets.QTableWidget(self.centralwidget)
        self.tableWidget.setGeometry(QtCore.QRect(50, 320, 700, 200))
        self.tableWidget.setColumnCount(4)
        self.tableWidget.setHorizontalHeaderLabels(["ID", "Judul Buku", "Penulis", "Kategori"])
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

        # Connect the button to the action
        self.pushButton_4.clicked.connect(self.show_books_in_category)

    def retranslateUi(self, MainWindow):
        _translate = QtCore.QCoreApplication.translate
        MainWindow.setWindowTitle(_translate("MainWindow", "Pengelompokan Buku"))
        self.label.setText(_translate("MainWindow", "PENGELOMPOKAN BUKU"))
        self.label_2.setText(_translate("MainWindow", "PILIH KATEGORI :"))
        self.label_6.setText(_translate("MainWindow", "DAFTAR BUKU DALAM KATEGORI"))
        self.pushButton_4.setText(_translate("MainWindow", "LIHAT TABEL BUKU"))

    # Function to display selected category books in table
    def show_books_in_category(self):
        selected_category = self.comboBox.currentText()
        print(f"Kategori yang dipilih: {selected_category}")

        # Clear previous rows
        self.tableWidget.setRowCount(0)

        # Sample data for different categories
        books_data = {
            "Fiksi": [
                (1, "Hujan", "Tere Liye", "Fiksi"),
                (2, "Yuval Noah Hara", "Sapiens: Riwayat Umat Manusia", "Fiksi")
            ],
            "Non-Fiksi": [
                (3, "Malcolm Gladwell", "Outliers: The Story of Success", "Non-Fiksi"),
                (4, "Michelle Obama", "Becoming", "Non-Fiksi")
            ],
            "Pendidikan": [
                (5, "	Paulo Freire", "	Pedagogy of the Oppressed", "Pendidikan"),
                (6, "Sugata Mitra", "The Hole in the Wall", "Pendidikan")
            ],
            "Teknologi": [
                (7, "	Ray Kurzweili 1", "Penulis 7", "Teknologi"),
                (8, "Erik Brynjolfsson & Andrew McAfee", "The Second Machine Age", "Teknologi")
            ],
            "Sains": [
                (9, "Stephen Hawking", "A Brief History of Time", "Sains"),
                (10, "Carl Sagan", "Cosmos", "Sains")
            ]
        }

        # Get the books for the selected category
        if selected_category in books_data:
            books = books_data[selected_category]

            # Populate the table with the books of the selected category
            for book in books:
                row_position = self.tableWidget.rowCount()
                self.tableWidget.insertRow(row_position)

                for col, data in enumerate(book):
                    self.tableWidget.setItem(row_position, col, QtWidgets.QTableWidgetItem(str(data)))

if __name__ == "__main__":
    import sys
    app = QtWidgets.QApplication(sys.argv)
    MainWindow = QtWidgets.QMainWindow()
    ui = Ui_MainWindow()
    ui.setupUi(MainWindow)
    MainWindow.show()
    sys.exit(app.exec_())
