import certifi
from PyQt5.QtWidgets import QPushButton, QWidget, QHBoxLayout, QComboBox, QMessageBox
from PyQt5.QtWidgets import QAbstractItemView, QVBoxLayout, QTableWidget, QTableWidgetItem
from PyQt5.QtCore import Qt
from PyQt5.QtGui import QColor
import mysql.connector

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
        self.ddMonth.setFixedWidth(250)

        self.ddYear.addItems(["--Select a year--", "2026", "2027"])
        self.ddYear.setFixedWidth(250)
        
        self.btnFetch.clicked.connect(self.btn_onClick)
        self.btnFetch.setFixedWidth(100)

        self.tableData.setFixedWidth(565)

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

        self.setLayout(BV_vbox)

    def btn_onClick(self):
        #initialises table view
        self.table_data = []
        self.month = self.ddMonth.currentText()
        self.year = self.ddYear.currentText()
        self.formatTable()

    def formatTable(self):
        #checks inputs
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

        if not self.year == "--Select a year--" and not self.month == "--Select a month--":
            self.sqlExecute(start_date, end_date)
        
            self.tableData.setRowCount(len(self.table_data))
            self.tableData.setColumnCount(5)
            self.tableData.setHorizontalHeaderLabels(["S.NO.", "CATEGORY", "COUNT", "PLANNED BUDGET", "ACTUAL EXPENSE"]) 

            self.displayTable()       
            
            self.tableData.resizeColumnsToContents()
            self.tableData.setEditTriggers(QAbstractItemView.NoEditTriggers)

    def sqlExecute(self, start_date, end_date):
        #executes query to fetch data from DB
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
            self.myresult = ()
            query= ""
            
            #House Expenses
            query = f"""
                SELECT COALESCE(COUNT(*),0), COALESCE(SUM(amount), 0) FROM expenses
                WHERE date >= \"{start_date}\" AND date <= \"{end_date}\" AND subject LIKE \"House%\" AND type = \"Expense\";"""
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
        #formats data and displays table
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
