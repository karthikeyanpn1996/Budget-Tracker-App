import configparser
from PyQt5.QtWidgets import QApplication, QMainWindow, QLabel, QPushButton, QWidget, QHBoxLayout
from PyQt5.QtWidgets import QButtonGroup, QVBoxLayout, QMessageBox, QStackedWidget, QLineEdit, QDialog
from monthlyView import MonthlyView
from budgetView import BudgetView
from makeEntry import MakeEntry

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
        #checking login credentials
        username = self.username.text()
        password = self.password.text()

        config = configparser.ConfigParser()
        config.read("config.ini")

        stored_username = config["LOGIN"]["username"]
        stored_password = config["LOGIN"]["password"]

        if username == stored_username and password == stored_password:
            self.logged_username = username
            self.logged_password = password
            self.accept()
        else:
            QMessageBox.warning(
                self, "Login Error",
                "Invalid username or password!"
            )

class MainWindow(QMainWindow):
    def __init__(self, username, password):
        super().__init__()
        self.setWindowTitle("Budget Tracker")
        self.resize(1000,930)
        self.username = username
        self.password = password
        self.btnMonthViewPage = QPushButton("Monthly Transactions View", self) #page 1
        self.btnBudgetViewPage = QPushButton("Budget Tracking View", self) #page 2
        self.btnMakeEntryPage = QPushButton("Make an Entry", self) #page 3

        self.pages = QStackedWidget() #page navigation

        self.initUI()

    def center_window(self):
        #centering window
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
        #navigate page on button press
        if page_name not in self.page_dict:
            return

        self.pages.setCurrentWidget(self.page_dict[page_name])
