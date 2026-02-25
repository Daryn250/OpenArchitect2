from PySide6.QtWidgets import (
    QToolBar,
    QPushButton
)

class Atoolbar(QToolBar):
    def __init__(self, name):
        super().__init__(name)
        self.tool = lambda:None

    def placeTools(self, tools = []):
        for tool in tools:
            button = QPushButton(tool)
            button.clicked.connect() # TODO: Connect tools to their functions
            self.addWidget(button)