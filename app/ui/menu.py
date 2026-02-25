from PySide6.QtGui import QAction
from PySide6.QtWidgets import (
    QMenuBar,
)



class AMenuBar(QMenuBar):
    def __init__(self, parent):
        super().__init__(parent)

    def init_as_main(self):

        # Make main functions
        self.fileMenu = self.addMenu('&File') # The & makes Alt+F a shortcut
        self.editMenu = self.addMenu('&Edit')
        self.viewMenu = self.addMenu('&View')
        self.settingsMenu = self.addMenu('&Settings')
        self.helpMenu = self.addMenu('&Help')

        # Add actions to File menu
        newAction = QAction("New", self)
        openAction = QAction("Open", self)
        saveAction = QAction("Save", self)
        exportAction = QAction("Export", self)
        exitAction = QAction("Exit", self)

        self.fileMenu.addAction(openAction)
        self.fileMenu.addAction(newAction)
        self.fileMenu.addSeparator()
        self.fileMenu.addAction(saveAction)
        self.fileMenu.addAction(exportAction)
        self.fileMenu.addSeparator()
        self.fileMenu.addAction(exitAction)

        # Connect File actions
        exitAction.triggered.connect(self.close)



        # Add actions to Edit menu
        undoAction = QAction("Undo", self)
        redoAction = QAction("Redo", self)

        

        self.editMenu.addAction(undoAction)
        self.editMenu.addAction(redoAction)
        self.editMenu.addSeparator()

        self.floorMenu = self.editMenu.addMenu("Floor")


        floorUpAction = QAction("Up 1 Floor", self)
        floorDownAction = QAction("Down 1 Floor", self)

        self.floorMenu.addAction(floorUpAction)
        self.floorMenu.addAction(floorDownAction)

        # Connect Edit actions
        