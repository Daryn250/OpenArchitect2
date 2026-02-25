import sys
from PySide6.QtWidgets import (
    QApplication,
    QMainWindow,
    QLabel,
    QStatusBar,
    QPushButton,
    QMenuBar,
)
from PySide6.QtGui import (
    QAction,
)
from PySide6.QtCore import Qt

from ui.toolbar import Atoolbar
from ui.menu import AMenuBar
from core.canvas import CanvasView


class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()

        # Window properties
        self.setWindowTitle("OpenArchitect2")
        self.resize(1000, 800)

        # Central widget (REQUIRED for QMainWindow to show contents!!!!)
        self.canvas = CanvasView()
        self.setCentralWidget(self.canvas)

        self.setMenuBar(AMenuBar(self))
        self.menuBar().init_as_main()

        # Toolbar
        toolbar = Atoolbar("Tools")
        self.addToolBar(toolbar)
        toolbar.placeTools()


if __name__ == "__main__":
    app = QApplication(sys.argv) # runs everything

    window = MainWindow()
    window.show()

    sys.exit(app.exec())