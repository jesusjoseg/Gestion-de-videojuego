import sys

from PyQt5.QtWidgets import (QWidget, QApplication, QMainWindow, QMessageBox, QLineEdit, QCheckBox, QVBoxLayout,
                             QHBoxLayout, QLabel, QComboBox,QPushButton)


class Consola(QMainWindow):
    def __init__(self):
        super().__init__()

        self.setWindowTitle("Regrista Consolas")
        self.setMinimumSize(860,640)
        self.VentanaRegrista()
    def VentanaRegrista(self):
        Widget = QWidget()
        vertical1 = QVBoxLayout()
        capa1=QHBoxLayout()
        self.Label1 = QLabel("Companias")
        self.Compania=QComboBox()
        self.Compania.addItems(["---Seleciona Companias---","Sony","Nintendo","Microsoft","Sega", "Atari","PC","Otro"])
        capa1.addWidget(self.Label1)
        capa1.addWidget(self.Compania)
class Juego(QMainWindow):
    def __init__(self):
        super().__init__()
