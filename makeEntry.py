import certifi
from PyQt5.QtWidgets import QPushButton, QWidget, QHBoxLayout, QLineEdit, QGridLayout, QMessageBox, QAbstractItemView
from PyQt5.QtWidgets import QVBoxLayout, QTableWidget, QTableWidgetItem, QComboBox, QDateEdit, QCheckBox
from PyQt5.QtCore import Qt, QDate
from PyQt5.QtGui import QColor, QDoubleValidator
import mysql.connector
from datetime import datetime

class MakeEntry(QWidget):

    def __init__(self, username, password):
        super().__init__()
        self.username = username
        self.password = password
        self.ddEntryType = QComboBox(self)
        self.inDate = QDateEdit(self)
        self.inFromTo = QLineEdit(self)
        self.inSubject = QLineEdit(self)
        self.inAmount = QLineEdit(self)
        self.btnToTable = QPushButton("Add to Table", self)
        self.btnRemove = QPushButton("Remove from Table", self)
        self.tableData = QTableWidget(self)
        self.btnToDB = QPushButton("Finalize", self)
        self.btnConfirm = QPushButton("Confirm", self)
        self.btnCancel = QPushButton("Cancel", self)

        self.sno = 0
        self.table_data = []
        self.sqlQuery = []
        self.prodChkBox = []

        self.initUI()

    def initUI(self):
        self.ddEntryType.addItems(["--Select Entry Type--", "Income", "Expense"])
        self.ddEntryType.setFixedWidth(500)

        self.inDate.setCalendarPopup(True)
        self.inDate.setDisplayFormat("dd-MM-yyyy")
        self.inDate.setDate(QDate.currentDate())
        self.inDate.setFixedWidth(250)

        self.inFromTo.setFixedWidth(250)

        self.ddEntryType.currentTextChanged.connect(self.update_placeholder)

        self.inSubject.setPlaceholderText("Enter the Subject")
        self.inSubject.setFixedWidth(250)

        self.inAmount.setPlaceholderText("Enter the amount (0.00)")
        validator = QDoubleValidator(0.00, 99999.99, 2)
        self.inAmount.setValidator(validator)
        self.inAmount.setFixedWidth(250)

        self.btnToTable.clicked.connect(self.btn_onClick)
        self.btnToTable.setFixedWidth(200)

        self.btnRemove.clicked.connect(self.btn_removeData)
        self.btnRemove.setFixedWidth(200)
        self.btnRemove.hide()
        
        self.tableData.setFixedHeight(500)
        self.tableData.setFixedWidth(900)

        self.btnToDB.clicked.connect(self.sendToDB)
        self.btnToDB.setFixedWidth(200)
        self.btnToDB.hide()

        self.btnConfirm.hide()
        self.btnConfirm.clicked.connect(self.deleteFromTable)
        self.btnCancel.hide()
        self.btnCancel.clicked.connect(self.displayTable)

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
                                }
                                QPushButton{
                                    background-color: hsl(217, 100%, 60%);
                                }
                                QPushButton:hover {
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
                                    color: white;
                                    font-weight: bold;
                                    border: 1px solid #1B2631;
                                    padding: 5px;
                                }
                            """)
        
        grid = QGridLayout()
        
        # Row 0
        grid.addWidget(self.ddEntryType, 0, 0, 1, 2, Qt.AlignCenter)

        # Row 1
        grid.addWidget(self.inDate, 1, 0)
        grid.addWidget(self.inFromTo, 1, 1)

        # Row 2
        grid.addWidget(self.inSubject, 2, 0)
        grid.addWidget(self.inAmount, 2, 1)

        grid.setHorizontalSpacing(10)
        grid.setVerticalSpacing(8)
        grid.setColumnStretch(0, 0)
        grid.setColumnStretch(1, 0)
        grid.setAlignment(Qt.AlignLeft)

        hbox0 = QHBoxLayout()
        hbox0.addStretch()
        hbox0.addLayout(grid)
        hbox0.addStretch()

        hbox_btnToTable = QHBoxLayout()

        hbox_btnToTable.addStretch()
        hbox_btnToTable.addWidget(self.btnToTable)
        hbox_btnToTable.addWidget(self.btnRemove)
        hbox_btnToTable.addStretch() 

        hbox_tableData = QHBoxLayout()

        hbox_tableData.addStretch()
        hbox_tableData.addWidget(self.tableData)
        hbox_tableData.addStretch() 

        hbox_btnToDB = QHBoxLayout()

        hbox_btnToDB.addStretch()
        hbox_btnToDB.addWidget(self.btnToDB)
        hbox_btnToDB.addWidget(self.btnConfirm)
        hbox_btnToDB.addWidget(self.btnCancel)
        hbox_btnToDB.addStretch()       

        vbox = QVBoxLayout(self)

        vbox.addLayout(hbox0)
        vbox.addLayout(hbox_btnToTable)
        vbox.addLayout(hbox_tableData)
        vbox.addLayout(hbox_btnToDB)
        vbox.addStretch()

        self.setLayout(vbox)

        self.getSNOfromDB() #executing this function here so that the sno for entries is universal

    def btn_onClick(self):
        #initialises table view
        self.sno += 1 #from here on, for each click on "Add to Table" the sno will be increased by 1
        self.checkSubject()
        self.populateTable()

    def checkSubject(self):
        #if entry type is "Expense" and the Subject cannot be categorized based on expense type, adding "Misc. " in front of the Subject
        if self.ddEntryType.currentText() == "Expense":
            text = self.inSubject.text().lower()

            words = ["house", "groceries", "breakfast", "dinner", "lunch", "from", "to", "motorcycle", "sim recharge", "kontoführung", "lawyer insurance",
                    "subscription", "transfer", "train ticket", "d-ticket", "settlement"]

            if not any(word in text for word in words):
                if not text.startswith("misc."):
                    self.inSubject.setText("Misc. " + self.inSubject.text())
            else:
                self.inSubject.setText(self.inSubject.text().capitalize())

    def update_placeholder(self, text):
        #based on Expense type, updating the Placeholder for From/To field
        if text == "Income":
            self.inFromTo.setPlaceholderText("Enter the sender")
        elif text == "Expense":
            self.inFromTo.setPlaceholderText("Enter the receiver")
        else:
            self.inFromTo.setPlaceholderText("")

    def getSNOfromDB(self):
        #gets last sno of entries from DB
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
        
        mycursor.execute(f"SELECT COALESCE(MAX(`S.NO.`),0) FROM expenses;")
        self.myresult = mycursor.fetchall()

        self.sno = int(self.myresult[0][0])

    def populateTable(self):
        #checks inputs
        try:
            
            date = datetime.strptime(self.inDate.text(), "%d-%m-%Y").date()
            if self.ddEntryType.currentText() == "Income" or self.ddEntryType.currentText() == "Expense":
                entry = (self.sno, date, self.inFromTo.text(), 
                         self.inSubject.text(), float(self.inAmount.text()), self.ddEntryType.currentText())
        
            self.table_data.append(entry)

            if len(self.table_data) > 0:
                self.btnRemove.show()

            self.displayTable()       

            self.tableData.setColumnWidth(0, 1)
            self.tableData.setColumnWidth(1, 50)
            self.tableData.setColumnWidth(2, 100)
            self.tableData.setColumnWidth(3, 220)
            self.tableData.setColumnWidth(4, 275)
            self.tableData.setColumnWidth(5, 120)
            self.tableData.setColumnWidth(6, 80)
            self.tableData.setEditTriggers(QAbstractItemView.NoEditTriggers)

        except IndexError:
            QMessageBox.warning(self, "Error", "Enter all data")
        
        except ValueError:
            QMessageBox.warning(self, "Error", "Enter all data")

        except mysql.connector.errors.ProgrammingError:
            QMessageBox.warning(self, "Error", "Database Access Error")

        except UnboundLocalError:
            QMessageBox.warning(self, "Error", "Check entries")

        except mysql.connector.errors.DatabaseError:
            QMessageBox.warning(self, "Error", "Select a month")
 
        self.ddEntryType.setCurrentText("--Select Entry Type--")
        self.inFromTo.setText("")
        self.inSubject.setText("")
        self.inAmount.setText("")
    
    def displayTable(self):
        #displays fetched data from DB (without checkboxes)
        self.btnConfirm.hide()
        self.btnCancel.hide()
        self.btnToDB.show()

        self.tableData.setRowCount(len(self.table_data))
        self.tableData.setColumnCount(len(self.table_data[0])+1)
        self.tableData.setHorizontalHeaderLabels(["", "S.NO.", "DATE", "FROM/TO", "SUBJECT", "AMOUNT (in €)", "TYPE"])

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
        self.btnToDB.hide()
        
    def sendToDB(self):
        #Pushes entries from the Table to DB
        self.tableData.setRowCount(0)
        try:
            mydb = mysql.connector.connect(
                host = "",
                port = 4000,
                user = self.username,
                password = self.password,
                database = "mydb",
                ssl_ca = certifi.where()
            )

            mycursor = mydb.cursor()

            for data in self.table_data:
                query = f"({data[0]}, \"{data[1]}\", \"{data[2]}\", \"{data[3]}\", {data[4]}, \"{data[5]}\")"
                self.sqlQuery.append(query)

            toDB = "INSERT INTO EXPENSES VALUES "

            for i in range (0,len(self.sqlQuery)):
                if i == len(self.sqlQuery)-1:
                    toDB = toDB + self.sqlQuery[i]
                else:
                    toDB = toDB +  self.sqlQuery[i] + ", "

            mycursor.execute(toDB)

            mydb.commit()

            mycursor.close()
            mydb.close()

            QMessageBox.information(self, "Success", "Data uploaded")

            self.table_data = []

        except IndexError:
            QMessageBox.warning(self, "Error", "4. No data found")

        except mysql.connector.errors.ProgrammingError:
            QMessageBox.warning(self, "Error", "Nothing to finalize")
            self.tableData.setRowCount(0)
            self.tableData.setColumnCount(0)

        except UnboundLocalError:
            QMessageBox.warning(self, "Error", "Database Access Error")
            self.tableData.setRowCount(0)
            self.tableData.setColumnCount(0)

        except mysql.connector.errors.DatabaseError:
            QMessageBox.warning(self, "Error", "Unknown Error")
            self.tableData.setRowCount(0)
            self.tableData.setColumnCount(0)

    def deleteFromTable(self):
        #deletes selected entries from the Table
        count = 0

        for i in range(0, len(self.prodChkBox)):
            if self.prodChkBox[i].isChecked():
                    count += 1

        if count > 0:
            for i in range(len(self.prodChkBox)-1, -1, -1):
                if self.prodChkBox[i].isChecked():
                    del self.table_data[i]

            QMessageBox.information(self, "Data Removed", "Data Removed successfully!")

            self.displayTable()

        else:
            QMessageBox.warning(self, "No Selection", "Please select at least one entry to delete!")
            return