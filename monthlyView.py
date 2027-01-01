import certifi
from PyQt5.QtWidgets import QLabel, QPushButton, QWidget, QHBoxLayout, QComboBox, QMessageBox
from PyQt5.QtWidgets import QAbstractItemView, QVBoxLayout, QTableWidget, QTableWidgetItem, QCheckBox
from PyQt5.QtCore import Qt
from PyQt5.QtGui import QColor
import mysql.connector
from datetime import date

class MonthlyView(QWidget):

    def __init__(self, username, password):
        super().__init__()
        self.username = username
        self.password = password
        self.ddMonth = QComboBox(self)
        self.ddYear = QComboBox(self)
        self.btnFetch = QPushButton("Fetch", self)
        self.btnRemove = QPushButton("Remove data", self)
        self.tableData = QTableWidget(self)
        self.btnConfirm = QPushButton("Confirm", self)
        self.btnCancel = QPushButton("Cancel", self)
        self.table_data = []
        self.month = ""
        self.year = ""
        self.prodChkBox = []
        self.balanceLabel = QLabel("", self)
        
        self.initUI()

    def initUI(self):
        self.ddMonth.addItems(["--Select a month--", "January", "February", "March", "April", "May", "June",
                                "July", "August", "September", "October", "November", "December"])
        self.ddMonth.setFixedWidth(250)

        self.ddYear.addItems(["--Select a year--", "2026", "2027"])
        self.ddYear.setFixedWidth(250)
        
        self.btnFetch.clicked.connect(self.btn_onClick)
        self.btnFetch.setFixedWidth(100)

        self.btnRemove.clicked.connect(self.btn_removeData)
        self.btnRemove.setFixedWidth(150)
        self.btnRemove.hide()

        self.btnConfirm.hide()
        self.btnConfirm.clicked.connect(self.deleteFromDB)
        self.btnCancel.hide()
        self.btnCancel.clicked.connect(self.displayTable)
        
        self.tableData.setFixedWidth(810)
        self.tableData.setFixedHeight(600)

        self.balanceLabel.setAlignment(Qt.AlignCenter)

        self.balanceLabel.setObjectName("balanceLabel")
        self.btnRemove.setObjectName("btnRemove")
        self.btnConfirm.setObjectName("btnConfirm")
        
        self.setStyleSheet("""
                                QComboBox{
                                    font-size: 15px;
                                }
                                QPushButton{
                                    font-size: 20px;
                                    padding: 10px;
                                    border: 2px solid;
                                    border-radius: 22px;
                                    margin: 5px;
                                    background-color: hsl(217, 100%, 60%);
                                }
                                QPushButton:hover{
                                    background-color: hsl(217, 100%, 40%);
                                }
                                QPushButton#btnConfirm,
                                QPushButton#btnRemove {
                                    border: 2px solid hsl(4, 60%, 50%);                               
                                    background-color: hsl(4, 60%, 50%);
                                }
                                QPushButton#btnConfirm:hover,
                                QPushButton#btnRemove:hover {
                                    border: 2px solid hsl(4, 60%, 40%);
                                    background-color: hsl(4, 60%, 40%);
                                }
                                QLabel#balanceLabel{
                                    font-size: 20px;
                                    margin-bottom: 20px;
                                    color: hsl(129, 100%, 42%);
                                }
                                QTableWidget {
                                    gridline-color: black;
                                    border: 0px;
                                    background-color: transparent;
                                }
                                QTableCornerButton::section {
                                    background-color: transparent;
                                    border: none;
                                }

                                QHeaderView::section {
                                    background-color: #2E4053;
                                    border: 1px solid #1B2631;
                                    color: white;
                                    font-weight: bold;
                                    padding: 5px;
                                }
                            """)
        
        # Horizontal layout
        hbox_input = QHBoxLayout()

        hbox_input.addStretch()
        hbox_input.addWidget(self.ddMonth)
        hbox_input.addWidget(self.ddYear)
        hbox_input.addWidget(self.btnFetch)
        hbox_input.addWidget(self.btnRemove)
        hbox_input.addStretch()

        hbox_table = QHBoxLayout()

        hbox_table.addStretch()
        hbox_table.addWidget(self.tableData)
        hbox_table.addStretch()

        hbox_removeButtons = QHBoxLayout()
        hbox_removeButtons.addStretch()
        hbox_removeButtons.addWidget(self.btnConfirm)
        hbox_removeButtons.addWidget(self.btnCancel)
        hbox_removeButtons.addStretch()

        # Main vertical layout
        MV_vbox = QVBoxLayout(self)

        MV_vbox.addLayout(hbox_input)
        MV_vbox.addLayout(hbox_table)
        MV_vbox.addWidget(self.balanceLabel)
        MV_vbox.addLayout(hbox_removeButtons)
        MV_vbox.addStretch()

        self.setLayout(MV_vbox)

    def btn_onClick(self):
        #initialises table view 
        self.table_data = []
        self.month = self.ddMonth.currentText()
        self.year = self.ddYear.currentText()

        self.formatTable()
        
    def formatTable(self):
        #checks inputs and executes query to fetch data from DB
        start_date = ""
        end_date = ""
        month = 0
        year = ""
        
        match self.year:
            case "--Select a year--":
                QMessageBox.warning(self, "Error", "Select a year!")
            case "2026":
                start_date = "2026"
                end_date = "2026"
                year = "2026"
            case "2027":
                start_date = "2027"
                end_date = "2027"
                year = "2027"

        match self.month:
            case "--Select a month--":
                QMessageBox.warning(self, "Error", "Select a month!")
            case "January":
                start_date += "-01-01"
                end_date += "-01-31"
                month = 1
            case "February":
                start_date += "-02-01"
                end_date += "-02-28"
                month=2
            case "March":
                start_date += "-03-01"
                end_date += "-03-31"  
                month=3              
            case "April":
                start_date += "-04-01"
                end_date += "-04-30"   
                month=4         
            case "May":
                start_date += "-05-01"
                end_date += "-05-31"
                month=5
            case "June":
                start_date += "-06-01"
                end_date += "-06-30"
                month=6
            case "July":
                start_date += "-07-01"
                end_date += "-07-31"  
                month=7              
            case "August":
                start_date += "-08-01"
                end_date += "-08-30"
                month=8
            case "September":
                start_date += "-09-01"
                end_date += "-09-30"
                month=9
            case "October":
                start_date += "-10-01"
                end_date += "-10-31"
                month=10
            case "November":
                start_date += "-11-01"
                end_date += "-11-30"  
                month=11
            case "December":
                start_date += "-12-01"
                end_date += "-12-31"
                month=12

        if not self.year == "--Select a year--" and not self.month == "--Select a month--":
            try:
                self.btnRemove.show()

                mydb = mysql.connector.connect(
                    host = "",
                    port = 4000,
                    user = self.username,
                    password = self.password,
                    database = "mydb",
                    ssl_ca = certifi.where()
                )

                mycursor = mydb.cursor()
                self.myresult = ()

                mycursor.execute(f"SELECT * FROM expenses WHERE date BETWEEN \"{start_date}\" and \"{end_date}\" ORDER BY DATE;")
                self.myresult = mycursor.fetchall()

                for x in self.myresult:
                    self.table_data.append(x)
                
                self.tableData.setRowCount(len(self.table_data))
                self.tableData.setColumnCount(len(self.table_data[0])+1)
                self.tableData.setHorizontalHeaderLabels(["", "S.NO.", "DATE", "FROM/TO", "SUBJECT", "AMOUNT", "TYPE"])

            except IndexError:
                QMessageBox.warning(self, "Error","No Data found")

            except mysql.connector.errors.ProgrammingError:
                QMessageBox.warning(self, "Error", "Unknown Error. Try Again!")
                self.tableData.setRowCount(0)
                self.tableData.setColumnCount(0)

            except UnboundLocalError:
                QMessageBox.warning(self, "Error", "No Data found")
                self.tableData.setRowCount(0)
                self.tableData.setColumnCount(0)

            except mysql.connector.errors.DatabaseError as err:
                QMessageBox.warning(self, "Error", "Enter all data")
                self.tableData.setRowCount(0)
                self.tableData.setColumnCount(0) 

        self.displayTable()

        self.tableData.setColumnWidth(0, 1)
        self.tableData.setColumnWidth(1, 50)
        self.tableData.setColumnWidth(2, 100)
        self.tableData.setColumnWidth(3, 200)
        self.tableData.setColumnWidth(4, 200)
        self.tableData.setColumnWidth(5, 100)
        self.tableData.setColumnWidth(6, 80)
        self.tableData.setEditTriggers(QAbstractItemView.NoEditTriggers)

        #Accessing Balance from DB
        final_balance = 0
        try:
            while True:

                balance = self.get_monthly_balance(mydb, year, month)
                final_balance += balance

                # Stop when the initial balance month is reached
                if year == "2026" and month == 1:
                    break

                month -= 1

                if month == 0:
                    month = 12
                    year = int(year)
                    year -= 1
                    year = str(year)

            self.balanceLabel.setText(f"Balance as of {self.month} {self.year}: € "+str(final_balance))
        
        except UnboundLocalError:
            pass
    
    def displayTable(self):
        #displays fetched data from DB (without checkboxes)
        self.btnConfirm.hide()
        self.btnCancel.hide()

        for i in range(0,len(self.table_data)):
            item_sno = QTableWidgetItem(str(self.table_data[i][0]))
            item_date = QTableWidgetItem(str(self.table_data[i][1].strftime("%d %b %Y")))
            item_fromto = QTableWidgetItem(self.table_data[i][2])
            item_subject = QTableWidgetItem(self.table_data[i][3])
            item_amount = QTableWidgetItem("€"+str(self.table_data[i][4]))
            item_type = QTableWidgetItem(self.table_data[i][5])

            item_sno.setTextAlignment(Qt.AlignCenter)
            item_date.setTextAlignment(Qt.AlignCenter)
            item_fromto.setTextAlignment(Qt.AlignLeft | Qt.AlignVCenter)
            item_subject.setTextAlignment(Qt.AlignLeft | Qt.AlignVCenter)
            item_amount.setTextAlignment(Qt.AlignRight | Qt.AlignVCenter)
            item_type.setTextAlignment(Qt.AlignCenter)

            if self.table_data[i][5] == "Expense":
                item_sno.setBackground(QColor.fromHsl(0, 97, 98))
                item_date.setBackground(QColor.fromHsl(0, 97, 98))
                item_fromto.setBackground(QColor.fromHsl(0, 97, 98))
                item_subject.setBackground(QColor.fromHsl(0, 97, 98))
                item_amount.setBackground(QColor.fromHsl(0, 97, 98))
                item_type.setBackground(QColor.fromHsl(0, 97, 98))
            else:
                item_sno.setBackground(QColor.fromHsl(129, 100, 98))
                item_date.setBackground(QColor.fromHsl(129, 100, 98))
                item_fromto.setBackground(QColor.fromHsl(129, 100, 98))
                item_subject.setBackground(QColor.fromHsl(129, 100, 98))
                item_amount.setBackground(QColor.fromHsl(129, 100, 98))
                item_type.setBackground(QColor.fromHsl(129, 100, 98))                

            self.tableData.removeCellWidget(i, 0)
            self.tableData.setItem(i, 1, item_sno)
            self.tableData.setItem(i, 2, item_date)
            self.tableData.setItem(i, 3, item_fromto)
            self.tableData.setItem(i, 4, item_subject)
            self.tableData.setItem(i, 5, item_amount)
            self.tableData.setItem(i, 6, item_type)

    def btn_removeData(self):
        #displays checkboxes for all entries to give option to delete them
        self.prodChkBox = []

        for i in range(0,len(self.table_data)):

            self.prodChkBox.append(QCheckBox())
            item_sno = QTableWidgetItem(str(self.table_data[i][0]))
            item_date = QTableWidgetItem(str(self.table_data[i][1].strftime("%d %b %Y")))
            item_fromto = QTableWidgetItem(self.table_data[i][2])
            item_subject = QTableWidgetItem(self.table_data[i][3])
            item_amount = QTableWidgetItem("€"+str(self.table_data[i][4]))
            item_type = QTableWidgetItem(self.table_data[i][5])

            item_sno.setTextAlignment(Qt.AlignCenter)
            item_date.setTextAlignment(Qt.AlignCenter)
            item_fromto.setTextAlignment(Qt.AlignLeft | Qt.AlignVCenter)
            item_subject.setTextAlignment(Qt.AlignLeft | Qt.AlignVCenter)
            item_amount.setTextAlignment(Qt.AlignRight | Qt.AlignVCenter)
            item_type.setTextAlignment(Qt.AlignCenter)

            if self.table_data[i][5] == "Expense":
                item_sno.setBackground(QColor.fromHsl(0, 97, 98))
                item_date.setBackground(QColor.fromHsl(0, 97, 98))
                item_fromto.setBackground(QColor.fromHsl(0, 97, 98))
                item_subject.setBackground(QColor.fromHsl(0, 97, 98))
                item_amount.setBackground(QColor.fromHsl(0, 97, 98))
                item_type.setBackground(QColor.fromHsl(0, 97, 98))
            else:
                item_sno.setBackground(QColor.fromHsl(129, 100, 98))
                item_date.setBackground(QColor.fromHsl(129, 100, 98))
                item_fromto.setBackground(QColor.fromHsl(129, 100, 98))
                item_subject.setBackground(QColor.fromHsl(129, 100, 98))
                item_amount.setBackground(QColor.fromHsl(129, 100, 98))
                item_type.setBackground(QColor.fromHsl(129, 100, 98))   

            self.tableData.setCellWidget(i, 0, self.prodChkBox[i])
            self.tableData.setItem(i, 1, item_sno)
            self.tableData.setItem(i, 2, item_date)
            self.tableData.setItem(i, 3, item_fromto)
            self.tableData.setItem(i, 4, item_subject)
            self.tableData.setItem(i, 5, item_amount)
            self.tableData.setItem(i, 6, item_type)

        self.btnConfirm.show()
        self.btnCancel.show()

    def get_monthly_balance(self, mydb, year, month):
        #fetches monthly balance from DB for year and month
        try:
            query = """
                SELECT
                    COALESCE(SUM(
                        CASE
                            WHEN type = 'Income' THEN amount
                            WHEN type = 'Expense' THEN -amount
                            ELSE 0
                        END
                    ), 0)
                FROM Expenses
                WHERE date >= %s
                AND date < %s
            """
            year = int(year)

            start_date = date(year, month, 1)
            if month == 12:
                end_date = date(year + 1, 1, 1)
            else:
                end_date = date(year, month + 1, 1)

            cursor = mydb.cursor()
        
            cursor.execute(query, (start_date, end_date))
            monthly_transactions = cursor.fetchone()[0]

            return monthly_transactions

        except ValueError:
            pass

        finally:
            cursor.close()

    def deleteFromDB(self):
        #deteles selected entries from DB
        count = 0
        for i in range(0, len(self.prodChkBox)):
            if self.prodChkBox[i].isChecked():
                    count += 1

        if count > 0:
            mydb = mysql.connector.connect(
                host = "",
                port = 4000,
                user = self.username,
                password = self.password,
                database = "mydb",
                ssl_ca = certifi.where()
            )

            mycursor = mydb.cursor()

            for i in range(0, len(self.prodChkBox)):
                if self.prodChkBox[i].isChecked():
                    mycursor.execute(f"DELETE FROM Expenses where `s.no.` = {self.table_data[i][0]};")

            mydb.commit()

            mycursor.close()
            mydb.close()

            QMessageBox.information(self, "Data Removed", "Data Removed successfully!")

            self.displayTable()

        else:
            QMessageBox.warning(self, "No Selection", "Please select at least one entry to delete!")
            return