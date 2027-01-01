import sys
from PyQt5.QtWidgets import QApplication, QDialog
from PyQt5.QtCore import QTimer
from mainWindow import LoginWindow, MainWindow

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