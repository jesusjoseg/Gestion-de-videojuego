from datetime import datetime
import  sys

from PyQt5.QtWidgets import (QApplication, QMainWindow, QPushButton, QLabel, QLineEdit,
                             QWidget, QHBoxLayout, QCheckBox, QVBoxLayout, QTabWidget, QComboBox, QStyle,
                             QTableWidget, QLayout, QSpinBox, QFileDialog, QMessageBox, QAction, QHeaderView)
from Funciones import Funcione
from base import Database
from PyQt5.QtCore import Qt
from PyQt5.QtGui import (QIcon,QKeySequence)
class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.fu = Funcione()
        self.menubara()
        self.ventana1()
        self.setMinimumSize(860,520)
        self.resize(1020,620)

        ### Menu de barra
    def menubara(self):
        Bar=self.menuBar()
        ### Archivos
        File=Bar.addMenu('File')
        act_agregar=QAction('+Agregar Consolas',self)
        act_agregar.setShortcut(QKeySequence("Ctrl+N"))
        act_agregar.triggered.connect(self.fu.agregar_consola)
        Agregar_juego = QAction('+Agregar Juego', self)
        Agregar_juego.setShortcut(QKeySequence("Ctrl+G"))
        Agregar_juego.triggered.connect(self.fu.agregar_juego)
        ExportaDB= QAction('Exportar Base de datos', self)
        ExportaDB.setShortcut(QKeySequence("Ctrl+B"))
        ExportaDB.triggered.connect(self.fu.Exporta_Database)
        ImportaDB= QAction('Importar Base de datos', self)
        ImportaDB.setShortcut(QKeySequence("Ctrl+I"))
        salir= QAction('Salir', self)
        salir.setShortcut(QKeySequence("Ctrl+Q"))
        salir.triggered.connect(self.close)
        File.addAction(act_agregar)
        File.addAction(Agregar_juego)
        File.addSeparator()
        File.addAction(ExportaDB)
        File.addAction(ImportaDB)
        File.addSeparator()
        File.addAction(salir)
        ### Edicion
        Edit=Bar.addMenu('Edit')
        Edita=QAction('Editar Consolas', self)
        Edita.setShortcut(QKeySequence("Ctrl+E"))
        Eliminar=QAction('Eliminar Consolas', self)
        Actuliza=QAction('Actualizar Tabla', self)
        Actuliza.setShortcut(QKeySequence("F5"))
        Actuliza.triggered.connect(self.fu.Actulizar_Tabla)
        Edit.addAction(Edita)
        Edit.addAction(Eliminar)
        Edit.addSeparator()
        Edit.addAction(Actuliza)
        Action=Bar.addAction('Action')
        cambia_indiomas =QAction("Cambia idiomas",self)
        Help=Bar.addMenu('Help')
        Acerca=QAction("Acerca de", self)
        Help.addAction(Acerca)
    def ventana1(self):
        Widget = QWidget()
        self.setCentralWidget(Widget)
        Widget.setStyleSheet("QWidget { background-color: rgb(255, 255, 255); }")
        self.setWindowTitle(f"todavia no tiene nombre")
        capa1=QHBoxLayout()
        vertical1=QVBoxLayout()
        vertical1.setContentsMargins(14,14,14,14)
        vertical1.setSpacing(10)
        self.Compania =QComboBox()
        self.Compania.addItems(["Sony","Nintendo","Xbox","PC","Sega","Altari"])
        self.boton = QPushButton('+ Agregar consola')
        self.boton.clicked.connect(self.fu.agregar_consola)
        self.tramision=QCheckBox("solo que Sirve para tramsiones")
        self.Buscar=QLineEdit()
        self.Buscar.setPlaceholderText("Buscar por nombre, modelo, y compania")
        self.Tabla=QTableWidget(0,8)
        self.Tabla.setHorizontalHeaderLabels(["ID","Compania","Consola","Modelo","Version","MOD","Trasmite","Equipo de Tramision"])
        self.Tabla.setSelectionBehavior(QTableWidget.SelectRows)
        self.Tabla.setSelectionMode(QTableWidget.SingleSelection)
        self.Tabla.setEditTriggers(QTableWidget.NoEditTriggers)
        self.Tabla.setAlternatingRowColors(True)
        self.Tabla.horizontalHeader().setSectionResizeMode(QHeaderView.Stretch)
        self.Tabla.setColumnHidden(0,True)
        acciones=QHBoxLayout()
        contado=0
        self.Contador=QLabel(f"Consolas regristado: {contado}")

        capa1.addWidget(self.Compania)
        capa1.addWidget(self.boton)
        capa1.addWidget(self.Buscar)
        capa1.addWidget(self.tramision)
        vertical1.addLayout(capa1)
        vertical1.addWidget(self.Tabla)
        Widget.setLayout(vertical1)
    def abri_Agregar(self):
        print("no se puede agregar por falta de ventana")
        ##self.setStyleSheet("""QPushButton {
                    ###       border-radius: 15px;
                       #    border: none;
                        #    background-color: #2c3e50;}""")

App = QApplication(sys.argv)
window = MainWindow()
window.show()
App.exec_()