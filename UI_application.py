import sys
import certifi
from PyQt5.QtWidgets import QApplication, QMainWindow, QLabel, QPushButton, QWidget, QHBoxLayout, QStackedWidget, QLineEdit, QDialog, QGridLayout
from PyQt5.QtWidgets import QAbstractItemView, QButtonGroup, QVBoxLayout, QTableWidget, QTableWidgetItem, QComboBox, QDateEdit, QMessageBox
from PyQt5.QtCore import Qt, QDate, QTimer
from PyQt5.QtGui import QColor, QDoubleValidator
import mysql.connector
from datetime import datetime, date

class LoginWindow(QDialog):
    def __init__(self):
        super().__init__()
        self.infoLabel = QLabel("Please Login")
        self.username = QLineEdit()
        self.password = QLineEdit()
        self.login_btn = QPushButton("Login")

        self.initUI()

    def initUI(self):
        self.setWindowTitle("User Login")
        self.setFixedSize(320, 200)

        self.username.setPlaceholderText("Username")

        self.password.setPlaceholderText("Password")
        self.password.setEchoMode(QLineEdit.Password)

        self.login_btn.clicked.connect(self.check_login)

        layout = QVBoxLayout()
        layout.addWidget(self.infoLabel)
        layout.addWidget(self.username)
        layout.addWidget(self.password)
        layout.addWidget(self.login_btn)

        self.setLayout(layout)

    def check_login(self):
        username = self.username.text()
        password = self.password.text()
        
        if username == "" and password == "":
            self.logged_username = username
            self.logged_password = password
            self.accept()
        else:
            QMessageBox.warning(
                self, "Login Error",
                "Invalid username or password!"
            )

class MonthlyView(QWidget):

    def __init__(self, username, password):
        super().__init__()
        self.username = username
        self.password = password
        self.ddMonth = QComboBox(self)
        self.ddYear = QComboBox(self)
        self.btnFetch = QPushButton("Fetch", self)
        self.tableData = QTableWidget(self)
        self.table_data = []
        self.month = ""
        self.year = ""
        self.balanceLabel = QLabel("", self)
        
        self.initUI()

    def initUI(self):
        self.ddMonth.addItems(["--Select a month--", "January", "February", "March", "April", "May", "June",
                                "July", "August", "September", "October", "November", "December"])
        self.ddMonth.setFixedWidth(350)

        self.ddYear.addItems(["--Select a year--", "2026", "2027"])
        self.ddYear.setFixedWidth(350)
        
        self.btnFetch.clicked.connect(self.btn_onClick)
        self.btnFetch.setFixedWidth(100)

        self.tableData.setFixedWidth(900)

        self.balanceLabel.setAlignment(Qt.AlignCenter)

        self.balanceLabel.setObjectName("balanceLabel")
        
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
        hbox = QHBoxLayout()

        hbox.addStretch()
        hbox.addWidget(self.ddMonth)
        hbox.addWidget(self.ddYear)
        hbox.addWidget(self.btnFetch)
        hbox.addStretch()

        hbox_table = QHBoxLayout()

        hbox_table.addStretch()
        hbox_table.addWidget(self.tableData)
        hbox_table.addStretch()

        # Main vertical layout
        MV_vbox = QVBoxLayout(self)

        MV_vbox.addLayout(hbox)
        MV_vbox.addLayout(hbox_table)
        MV_vbox.addWidget(self.balanceLabel)

    def btn_onClick(self):
        self.table_data = []
        self.month = self.ddMonth.currentText()
        self.year = self.ddYear.currentText()

        self.formatTable()
        
    def formatTable(self):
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
                mydb = ""

                mycursor = mydb.cursor()
                self.myresult = ()

                mycursor.execute(f"SELECT * FROM expenses WHERE date BETWEEN \"{start_date}\" and \"{end_date}\";")
                self.myresult = mycursor.fetchall()

                for x in self.myresult:
                    self.table_data.append(x)
                
                self.tableData.setRowCount(len(self.table_data))
                self.tableData.setColumnCount(len(self.table_data[0]))
                self.tableData.setHorizontalHeaderLabels(["S.NO.", "DATE", "FROM/TO", "SUBJECT", "AMOUNT", "TYPE"])

            except IndexError:
                QMessageBox.warning(self, "Error","1. No Data found")

            except mysql.connector.errors.ProgrammingError:
                QMessageBox.warning(self, "Error", "Unknown Error. Try Again!")
                self.tableData.setRowCount(0)
                self.tableData.setColumnCount(0)
                print("Check Database credentials") 

            except UnboundLocalError:
                QMessageBox.warning(self, "Error", "2. No Data found")
                self.tableData.setRowCount(0)
                self.tableData.setColumnCount(0)
                print("Check Database credentials")

            except mysql.connector.errors.DatabaseError as err:
                QMessageBox.warning(self, "Error", "Enter all data")
                print("Error Code:", err.errno)
                print("SQLSTATE:", err.sqlstate)
                print("Error Message:", err.msg)
                self.tableData.setRowCount(0)
                self.tableData.setColumnCount(0) 

        self.displayTable()       

        self.tableData.setColumnWidth(0, 50)
        self.tableData.setColumnWidth(1, 100)
        self.tableData.setColumnWidth(2, 220)
        self.tableData.setColumnWidth(3, 300)
        self.tableData.setColumnWidth(4, 80)
        self.tableData.setColumnWidth(5, 80)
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

            self.tableData.setItem(i, 0, item_sno)
            self.tableData.setItem(i, 1, item_date)
            self.tableData.setItem(i, 2, item_fromto)
            self.tableData.setItem(i, 3, item_subject)
            self.tableData.setItem(i, 4, item_amount)
            self.tableData.setItem(i, 5, item_type)

    def get_monthly_balance(self, mydb, year, month):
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

class BudgetView(QWidget):
    def __init__(self, username, password):
        super().__init__()
        self.username = username
        self.password = password
        self.ddMonth = QComboBox(self)
        self.ddYear = QComboBox(self)
        self.btnFetch = QPushButton("Fetch", self)
        self.tableData = QTableWidget(self)
        self.table_data = []
        self.month = ""
        self.year = ""
        self.sqlQuery = ""
        self.initUI()

    def initUI(self):
        self.ddMonth.addItems(["--Select a month--", "January", "February", "March", "April", "May", "June",
                                "July", "August", "September", "October", "November", "December"])
        self.ddMonth.setFixedWidth(350)

        self.ddYear.addItems(["--Select a year--", "2026", "2027"])
        self.ddYear.setFixedWidth(350)
        
        self.btnFetch.clicked.connect(self.btn_onClick)
        self.btnFetch.setFixedWidth(100)

        self.tableData.setFixedWidth(700)

        self.btnFetch.setObjectName("btnFetch")
        
        self.setStyleSheet("""
                                QComboBox{
                                    font-size: 15px;
                                }
                                QPushButton#btnFetch{
                                    font-size: 20px;
                                    padding: 10px;
                                    border: 2px solid;
                                    border-radius: 22px;
                                    margin: 5px;
                                    background-color: hsl(217, 100%, 60%);
                                }
                                QPushButton#btnFetch:hover{
                                    background-color: hsl(217, 100%, 40%);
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

        hbox = QHBoxLayout()

        hbox.addStretch()
        hbox.addWidget(self.ddMonth)
        hbox.addWidget(self.ddYear)
        hbox.addWidget(self.btnFetch)
        hbox.addStretch()

        hbox_table = QHBoxLayout()
        
        hbox_table.addStretch()
        hbox_table.addWidget(self.tableData)
        hbox_table.addStretch()

        # Main vertical layout
        BV_vbox = QVBoxLayout(self)

        BV_vbox.addLayout(hbox)
        BV_vbox.addLayout(hbox_table)
        BV_vbox.addStretch()

    def btn_onClick(self):
        self.table_data = []
        self.month = self.ddMonth.currentText()
        self.year = self.ddYear.currentText()
        self.formatTable()

    def formatTable(self):
        start_date = ""
        end_date = ""

        match self.year:
            case "--Select a year--":
                QMessageBox.warning(self, "Error", "Select a year")
            case "2026":
                start_date = "2026"
                end_date = "2026"
            case "2027":
                start_date = "2027"
                end_date = "2027"

        match self.month:
            case "--Select a month--":
                QMessageBox.warning(self, "Error", "Select a month")
            case "January":
                start_date += "-01-01"
                end_date += "-01-31"
            case "February":
                start_date += "-02-01"
                end_date += "-02-28"
            case "March":
                start_date += "-03-01"
                end_date += "-03-31"                
            case "April":
                start_date += "-04-01"
                end_date += "-04-30"            
            case "May":
                start_date += "-05-01"
                end_date += "-05-31"
            case "June":
                start_date += "-06-01"
                end_date += "-06-30"
            case "July":
                start_date += "-07-01"
                end_date += "-07-31"                
            case "August":
                start_date += "-08-01"
                end_date += "-08-30"
            case "September":
                start_date += "-09-01"
                end_date += "-09-30"
            case "October":
                start_date += "-10-01"
                end_date += "-10-31"
            case "November":
                start_date += "-11-01"
                end_date += "-11-30"                
            case "December":
                start_date += "-12-01"
                end_date += "-12-31"

        #for procedure in procedures_list:
        #    mycursor.execute(f"CALL {procedure}(\"{start_date}\", \"{end_date}\");")
        if not self.year == "--Select a year--" and not self.month == "--Select a month--":
            self.sqlExecute(start_date, end_date)
        
            self.tableData.setRowCount(len(self.table_data))
            self.tableData.setColumnCount(5)
            self.tableData.setHorizontalHeaderLabels(["S.NO.", "CATEGORY", "COUNT", "PLANNED BUDGET", "ACTUAL EXPENSE"]) 

            self.displayTable()       
            
            self.tableData.resizeColumnsToContents()
            self.tableData.setEditTriggers(QAbstractItemView.NoEditTriggers)

    def sqlExecute(self, start_date, end_date):
        try:
            mydb = ""
            mycursor = mydb.cursor()
            self.myresult = ()
            query= ""
            query = f"""
                SELECT
                    COALESCE(COUNT(*),0), COALESCE(SUM(amount), 0) FROM expenses
                WHERE date >= \"{start_date}\" AND date <= \"{end_date}\" AND subject LIKE \"House%\" AND type = \"Expense\";"""
            #House Expenses
            mycursor.execute(query)

            while True:
                if mycursor.with_rows:
                    self.myresult = mycursor.fetchall()
                    self.table_data.extend(self.myresult)

                if not mycursor.nextset():
                    break 

            #Groceries Expenses
            query = f"""
                SELECT COALESCE(COUNT(*),0), COALESCE(SUM(amount),0) FROM Expenses 
                WHERE type = \"Expense\" AND Subject = \"Groceries\" 
                AND date between \"{start_date}\" and \"{end_date}\";"""
            mycursor.execute(query)

            while True:
                if mycursor.with_rows:
                    self.myresult = mycursor.fetchall()
                    self.table_data.extend(self.myresult)

                if not mycursor.nextset():
                    break 

            #Motorcycle Expenses
            query = f"""
                SELECT COALESCE(count(amount),0), COALESCE(sum(amount),0) FROM expenses 
                WHERE date BETWEEN \"{start_date}\" AND \"{end_date}\" 
                AND (subject LIKE \"Motorcycle%\" or subject = \"Petrol\") and Type=\"Expense\";"""
            mycursor.execute(query)

            while True:
                if mycursor.with_rows:
                    self.myresult = mycursor.fetchall()
                    self.table_data.extend(self.myresult)

                if not mycursor.nextset():
                    break 

            #Ticket Expenses
            query = f"""
                SELECT COALESCE(count(amount),0), COALESCE(sum(amount),0) FROM expenses 
                WHERE date BETWEEN \"{start_date}\" AND \"{end_date}\"
                and (subject IN (\"Train Ticket\", \"D-Ticket\") and Type=\"Expense\");"""
            mycursor.execute(query)

            while True:
                if mycursor.with_rows:
                    self.myresult = mycursor.fetchall()
                    self.table_data.extend(self.myresult)

                if not mycursor.nextset():
                    break 

            #Eatout Expenses
            query = f"""
                SELECT COALESCE(count(amount),0), COALESCE(sum(amount),0) FROM expenses 
                WHERE date BETWEEN \"{start_date}\" AND \"{end_date}\"
                AND (subject IN ('Breakfast', 'Dinner', 'Lunch') AND Type = 'Expense');"""
            mycursor.execute(query)

            while True:
                if mycursor.with_rows:
                    self.myresult = mycursor.fetchall()
                    self.table_data.extend(self.myresult)

                if not mycursor.nextset():
                    break 

            #Regular Expenses
            query = f"""
                SELECT COALESCE(count(amount),0), COALESCE(sum(amount),0) FROM expenses 
                WHERE date BETWEEN \"{start_date}\" AND \"{end_date}\" 
                AND (subject IN (\"SIM Recharge\", \"Kontoführung\", \"Lawyer Insurance\") or subject like \"%Subscription\" and Type=\"Expense\");"""
            mycursor.execute(query)

            while True:
                if mycursor.with_rows:
                    self.myresult = mycursor.fetchall()
                    self.table_data.extend(self.myresult)

                if not mycursor.nextset():
                    break 

            #Savings
            query = f"""
                SELECT ((SELECT COALESCE(count(amount),0) FROM Expenses 
                WHERE type = \"Income\" and subject = \"Back Transfer\" and date BETWEEN \"{start_date}\" AND \"{end_date}\") 
                + 
                (SELECT COALESCE(count(amount),0) FROM Expenses WHERE type = \"Expense\" and subject LIKE \"Transfer%\" and date BETWEEN \"{start_date}\" AND \"{end_date}\")), 
                ((SELECT COALESCE(-SUM(amount),0) FROM Expenses WHERE type = \"Income\" and subject = \"Back Transfer\" and date BETWEEN \"{start_date}\" AND \"{end_date}\") 
                + (SELECT COALESCE(SUM(amount),0) FROM Expenses WHERE type = \"Expense\" and subject LIKE \"Transfer%\" and date BETWEEN \"{start_date}\" AND \"{end_date}\"));"""
            mycursor.execute(query)

            while True:
                if mycursor.with_rows:
                    self.myresult = mycursor.fetchall()
                    self.table_data.extend(self.myresult)

                if not mycursor.nextset():
                    break

            #Misc. Expenses
            query = f"""
                SELECT COALESCE(count(amount),0), COALESCE(sum(amount),0) FROM expenses 
                WHERE date BETWEEN \"{start_date}\" AND \"{end_date}\" and subject LIKE \"Misc.%\" and Type=\"Expense\";"""
            mycursor.execute(query)

            while True:
                if mycursor.with_rows:
                    self.myresult = mycursor.fetchall()
                    self.table_data.extend(self.myresult)

                if not mycursor.nextset():
                    break

            #Friends Expenses
            query = f"""
                SELECT (select COALESCE(count(amount),0) from expenses 
                where date between \"{start_date}\" and \"{end_date}\" and ((subject LIKE \"To%\" and Type=\"Expense\") or (subject LIKE \"From%\" and type = \"Income\"))), 
                ((SELECT COALESCE(sum(amount),0) FROM expenses WHERE date BETWEEN \"{start_date}\" AND \"{end_date}\" and subject LIKE \"To%\" and Type=\"Expense\") 
                + (SELECT COALESCE(-sum(amount),0) FROM expenses WHERE date BETWEEN \"{start_date}\" AND \"{end_date}\" and subject LIKE \"From%\" and Type=\"Income\"));"""
            mycursor.execute(query)

            while True:
                if mycursor.with_rows:
                    self.myresult = mycursor.fetchall()
                    self.table_data.extend(self.myresult)

                if not mycursor.nextset():
                    break

        except IndexError:
            QMessageBox.warning(self, "Error", "3. No Data found")

        except mysql.connector.errors.ProgrammingError:
            QMessageBox.warning(self, "Error", "Database Access Error")
            self.tableData.setRowCount(0)
            self.tableData.setColumnCount(0)
            print("Check Database credentials") 

        except UnboundLocalError:
            QMessageBox.warning(self, "Error", "Database Access Error")
            self.tableData.setRowCount(0)
            self.tableData.setColumnCount(0)
            print("Check Database credentials")

        except mysql.connector.errors.DatabaseError:
            QMessageBox.warning(self, "Error", "Select a month")
            self.tableData.setRowCount(0)
            self.tableData.setColumnCount(0) 
        
    def displayTable(self):
        expenseCatgeories = ("House Expenses", "Groceries", "Motorcycle Expenses", "Public Transport Expenses", "Eat Out Expenses",
                        "Regular Expenses", "Savings", "Miscellaneous Expenses", "Friends Expenses")
        plannedBudget = ["1400.00", "200.00", "250.00", "58.00", "100.00", "73.00", "900.00", "0.00", "0.00"]

        for i in range(0,len(self.table_data)):
            item_sno = QTableWidgetItem(str(i+1))
            item_categories = QTableWidgetItem(expenseCatgeories[i])
            item_count = QTableWidgetItem(str(self.table_data[i][0]))
            item_plannedBudget = QTableWidgetItem(plannedBudget[i]+"€")            
            item_amount = QTableWidgetItem(str(self.table_data[i][1])+"€")

            item_sno.setTextAlignment(Qt.AlignLeft | Qt.AlignVCenter)
            item_categories.setTextAlignment(Qt.AlignLeft | Qt.AlignVCenter)
            item_count.setTextAlignment(Qt.AlignCenter)
            item_plannedBudget.setTextAlignment(Qt.AlignRight | Qt.AlignVCenter)
            item_amount.setTextAlignment(Qt.AlignRight | Qt.AlignVCenter)
            
            self.tableData.setItem(i, 0, item_sno)
            self.tableData.setItem(i, 1, item_categories)
            self.tableData.setItem(i, 2, item_count)
            self.tableData.setItem(i, 3, item_plannedBudget)
            self.tableData.setItem(i, 4, item_amount)

            plannedBudget[i] = float(plannedBudget[i])

            if i <= 5:
                if plannedBudget[i]>self.table_data[i][1]:
                    item_amount.setBackground(QColor.fromHsl(129, 100, 98))
                else:
                    item_amount.setBackground(QColor.fromHsl(0, 97, 98))
            elif i == 6:
                if plannedBudget[i]<self.table_data[i][1]:
                    item_amount.setBackground(QColor.fromHsl(129, 100, 98))
                else:
                    item_amount.setBackground(QColor.fromHsl(0, 97, 98))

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
        self.tableData = QTableWidget(self)
        self.btnToDB = QPushButton("Finalize", self)

        self.sno = 0
        self.table_data = []
        self.sqlQuery = []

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
        
        self.tableData.setFixedHeight(500)
        self.tableData.setFixedWidth(900)

        self.btnToDB.clicked.connect(self.sendToDB)
        self.btnToDB.setFixedWidth(200)

        self.btnToTable.setObjectName("btnToTable")
        self.btnToDB.setObjectName("btnToDB")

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
                                QPushButton#btnToTable,
                                QPushButton#btnToDB{
                                    background-color: hsl(217, 100%, 60%);
                                }
                                QPushButton#btnToTable:hover,
                                QPushButton#btnToDB:hover {
                                    background-color: hsl(217, 100%, 40%);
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
        hbox_btnToTable.addStretch() 

        hbox_tableData = QHBoxLayout()

        hbox_tableData.addStretch()
        hbox_tableData.addWidget(self.tableData)
        hbox_tableData.addStretch() 

        hbox_btnToDB = QHBoxLayout()

        hbox_btnToDB.addStretch()
        hbox_btnToDB.addWidget(self.btnToDB)
        hbox_btnToDB.addStretch()       

        vbox = QVBoxLayout(self)

        vbox.addLayout(hbox0)
        vbox.addLayout(hbox_btnToTable)
        vbox.addLayout(hbox_tableData)
        vbox.addLayout(hbox_btnToDB)

    def btn_onClick(self):
        self.checkSubject()
        self.getSNOfromDB()
        self.populateTable()

    def checkSubject(self):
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
        if text == "Income":
            self.inFromTo.setPlaceholderText("Enter the sender")
        elif text == "Expense":
            self.inFromTo.setPlaceholderText("Enter the receiver")
        else:
            self.inFromTo.setPlaceholderText("")

    def getSNOfromDB(self):
        mydb = ""

        mycursor = mydb.cursor()
        self.myresult = ()
        
        mycursor.execute(f"SELECT COALESCE(MAX(`S.NO.`),0) FROM expenses;")
        self.myresult = mycursor.fetchall()

        self.sno = int(self.myresult[0][0])

    def populateTable(self):       
        try:
            date = datetime.strptime(self.inDate.text(), "%d-%m-%Y").date()
            if self.ddEntryType.currentText() == "Income" or self.ddEntryType.currentText() == "Expense":
                entry = (self.sno+len(self.table_data)+1, date, self.inFromTo.text(), 
                         self.inSubject.text(), float(self.inAmount.text()), self.ddEntryType.currentText())
        
            self.table_data.append(entry)

            self.tableData.setRowCount(len(self.table_data))
            self.tableData.setColumnCount(len(self.table_data[0]))
            self.tableData.setHorizontalHeaderLabels(["S.NO.", "DATE", "FROM/TO", "SUBJECT", "AMOUNT (in €)", "TYPE"])

            self.displayTable()       

            self.tableData.setColumnWidth(0, 50)
            self.tableData.setColumnWidth(1, 100)
            self.tableData.setColumnWidth(2, 220)
            self.tableData.setColumnWidth(3, 275)
            self.tableData.setColumnWidth(4, 120)
            self.tableData.setColumnWidth(5, 80)
            self.tableData.itemChanged.connect(self.validate_cell)
            self.tableData.itemChanged.connect(self.updateTableData)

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
 

        self.sno +=1
        self.ddEntryType.setCurrentText("--Select Entry Type--")
        self.inFromTo.setText("")
        self.inSubject.setText("")
        self.inAmount.setText("")
    
    def displayTable(self):
        self.tableData.blockSignals(True)

        for i in range(0,len(self.table_data)):            
            item_sno = QTableWidgetItem(str(self.table_data[i][0]))
            item_date = QTableWidgetItem(str(self.table_data[i][1].strftime("%d %b %Y")))
            item_fromto = QTableWidgetItem(self.table_data[i][2])
            item_subject = QTableWidgetItem(self.table_data[i][3])
            item_amount = QTableWidgetItem(str(self.table_data[i][4]))
            item_type = QTableWidgetItem(self.table_data[i][5])

            item_sno.setTextAlignment(Qt.AlignCenter)
            item_date.setTextAlignment(Qt.AlignCenter)
            item_fromto.setTextAlignment(Qt.AlignLeft | Qt.AlignVCenter)
            item_subject.setTextAlignment(Qt.AlignLeft | Qt.AlignVCenter)
            item_amount.setTextAlignment(Qt.AlignRight | Qt.AlignVCenter)
            item_type.setTextAlignment(Qt.AlignCenter)
             
            self.tableData.setItem(i, 0, item_sno)
            self.tableData.setItem(i, 1, item_date)
            self.tableData.setItem(i, 2, item_fromto)
            self.tableData.setItem(i, 3, item_subject)
            self.tableData.setItem(i, 4, item_amount)
            self.tableData.setItem(i, 5, item_type)

        self.tableData.blockSignals(False)
        
    def sendToDB(self):
        self.tableData.setRowCount(0)
        try:
            mydb = ""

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

        except IndexError:
            QMessageBox.warning(self, "Error", "4. No data found")

        except mysql.connector.errors.ProgrammingError:
            QMessageBox.warning(self, "Error", "Nothing to finalize")
            self.tableData.setRowCount(0)
            self.tableData.setColumnCount(0)
            print("Check Database credentials") 

        except UnboundLocalError:
            QMessageBox.warning(self, "Error", "Database Access Error")
            self.tableData.setRowCount(0)
            self.tableData.setColumnCount(0)
            print("Check Database credentials")

        except mysql.connector.errors.DatabaseError:
            QMessageBox.warning(self, "Error", "Unknown Error")
            self.tableData.setRowCount(0)
            self.tableData.setColumnCount(0)

    def validate_cell(self, item):
        if item.column() == 5:
            try:
                text = item.text()

                if not text == "Income" or not text == "Expense":
                    raise ValueError

                elif text == "Income" or text == "Expense":
                    self.table_data = [list(row) for row in self.table_data]
                    self.table_data[item.row()][item.column()] = text

            except ValueError:
                QMessageBox.warning(self, "Error", "Valid Type: Income (or) Expense")

        elif item.column() == 4:
            try:
                amount = float(item.text())

                self.table_data = [list(row) for row in self.table_data]
                self.table_data[item.row()][item.column()] = amount

                if amount <= 0:
                    raise ValueError

            except ValueError:
                QMessageBox.warning(self, "Error", "Enter valid amount")

        elif item.column() == 1:
            try:
                date = datetime.strptime(item.text(), "%d-%m-%Y").date()

                self.table_data = [list(row) for row in self.table_data]
                self.table_data[item.row()][item.column()] = date

            except ValueError:
                QMessageBox.warning(self, "Error", "Enter valid date")

    def updateTableData(self, item):
        row = item.row()
        column = item.column()

        new_value = item.text()

        try:
            # Convert only the selected row into a list
            data = list(self.table_data[row])

            if column == 0:
                new_value = int(new_value)

            elif column == 1:
                new_value = datetime.strptime(
                    new_value, "%d %b %Y"
                ).date()

            elif column == 3:
                new_value = new_value.capitalize()

            elif column == 4:
                new_value = float(new_value)

            data[column] = new_value

            # Replace the original tuple
            self.table_data[row] = tuple(data)

        except ValueError:
            #QMessageBox.warning(self, "Error", "Invalid data format")
            self.displayTable()

class MainWindow(QMainWindow):
    def __init__(self, username, password):
        super().__init__()
        self.setWindowTitle("Budget Tracker")
        self.username = username
        self.password = password
        self.btnMonthViewPage = QPushButton("Monthly Transactions View", self) #page 1
        self.btnBudgetViewPage = QPushButton("Budget Tracking View", self) #page 2
        self.btnMakeEntryPage = QPushButton("Make an Entry", self) #page 3

        self.pages = QStackedWidget() #page navigation

        self.initUI()

    def center_window(self):
        screen = QApplication.primaryScreen()
        screen_geometry = screen.availableGeometry()

        window_geometry = self.frameGeometry()

        x = screen_geometry.x() + (screen_geometry.width() - window_geometry.width()) // 2
        y = screen_geometry.y() + (screen_geometry.height() - window_geometry.height()) // 2

        self.move(x, y)

    def initUI(self):
        central_widget = QWidget()
        self.setCentralWidget(central_widget)
        
        #page buttons grouping is done in order to make them exclusive
        self.pageButtonGroup = QButtonGroup(self)
        self.pageButtonGroup.setExclusive(True)
        self.pageButtonGroup.addButton(self.btnMonthViewPage)
        self.pageButtonGroup.addButton(self.btnBudgetViewPage)
        self.pageButtonGroup.addButton(self.btnMakeEntryPage)

        self.btnMonthViewPage.setCheckable(True)
        self.btnBudgetViewPage.setCheckable(True)
        self.btnMakeEntryPage.setCheckable(True)

        # Set default active button
        self.btnMonthViewPage.setChecked(True)
        
        self.btnMonthViewPage.setObjectName("btnMonthViewPage")
        self.btnBudgetViewPage.setObjectName("btnBudgetViewPage")
        self.btnMakeEntryPage.setObjectName("btnMakeEntryPage")
        
        self.setStyleSheet("""
                            QPushButton#btnMonthViewPage,
                            QPushButton#btnBudgetViewPage,
                            QPushButton#btnMakeEntryPage {
                                font-size: 25px;
                                padding: 10px;
                                border-radius: 12px;
                                background-color: hsl(143, 11%, 17%);
                                color: white;
                            }

                            QPushButton#btnMonthViewPage:hover,
                            QPushButton#btnBudgetViewPage:hover,
                            QPushButton#btnMakeEntryPage:hover {
                                background-color: hsl(143, 11%, 27%);
                            }
                            QPushButton#btnMonthViewPage:checked,
                            QPushButton#btnBudgetViewPage:checked, 
                            QPushButton#btnMakeEntryPage:checked {
                                background-color: hsl(146, 89%, 33%);
                                border: 2px solid hsl(146, 89%, 33%);
                            }
                        """)

        main_vbox = QVBoxLayout()

        hPageViewer = QHBoxLayout()

        hPageViewer.addWidget(self.btnMonthViewPage)
        hPageViewer.addWidget(self.btnBudgetViewPage)
        hPageViewer.addWidget(self.btnMakeEntryPage)

        self.page_dict = {
            "monthlyView": MonthlyView(self.username, self.password),
            "budgetView": BudgetView(self.username, self.password),
            "makeEntry": MakeEntry(self.username, self.password),
        }

        for page in self.page_dict.values():
            self.pages.addWidget(page)

        main_vbox.addLayout(hPageViewer,1)
        main_vbox.addWidget(self.pages,3)
        
        central_widget.setLayout(main_vbox)

        #lambda creates a pesudo function in place of original, in order to avoid runtime error
        self.btnMonthViewPage.clicked.connect(
            lambda: self.navigate_page("monthlyView")
        )

        self.btnBudgetViewPage.clicked.connect(
            lambda: self.navigate_page("budgetView")
        )

        self.btnMakeEntryPage.clicked.connect(
            lambda: self.navigate_page("makeEntry")
        )

        self.navigate_page("monthlyView") #calling another function to navigate pages

    def navigate_page(self, page_name):

        if page_name not in self.page_dict:
            return

        self.pages.setCurrentWidget(self.page_dict[page_name])

if __name__ == "__main__":
    app = QApplication(sys.argv)
    
    # Display login first
    login = LoginWindow()

    if login.exec_() == QDialog.Accepted:
        username = login.logged_username
        password = login.logged_password

        window = MainWindow(username, password)
        window.show()

        # Center after Windows has calculated the window dimensions
        QTimer.singleShot(0, window.center_window)
        sys.exit(app.exec_())

    else:
        sys.exit(0)