import sys

from PyQt6.QtWidgets import QApplication
from PyQt6.QtGui import QIcon

from login import LoginWindow
from utils import resource_path

app = QApplication(sys.argv)

app.setWindowIcon(
    QIcon(resource_path("assets/logo.ico"))
)

ventana = LoginWindow()
ventana.show()

sys.exit(app.exec())