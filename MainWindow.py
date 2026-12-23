from datetime import datetime
import  sys

from PyQt5.QtWidgets import (QApplication, QMainWindow, QPushButton, QLabel, QLineEdit,
                             QWidget, QHBoxLayout, QCheckBox, QVBoxLayout, QTabWidget, QComboBox, QStyle,
                             QTableWidget, QLayout, QSpinBox, QFileDialog, QMessageBox, QAction, QHeaderView,QDialog,
                             QTableWidgetItem)
from Funciones import Funcione
from Traducion import obtener_text
from base import Database
from Temas import Nombre_Temas, obtener_tema
from PyQt5.QtCore import Qt
from PyQt5.QtGui import (QIcon,QKeySequence)
from DialogoPanel import  Consola,Juego
class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.fu = Funcione()
        self.tema = self.fu.obtner_tema()
        self.menubara()
        self.ventana1()
        self.setMinimumSize(860,520)
        self.resize(1020,620)
        self.Aplicar_tema(self.tema,guardar=False)
        self.idioma=self.fu.obtener_idioma()
        self.Actuliza_Tabla()

        ### Menu de barra
    def menubara(self):
        Bar=self.menuBar()
        ### Archivos
        File=Bar.addMenu('File')
        act_agregar=QAction('+Agregar Consolas',self)
        act_agregar.setShortcut(QKeySequence("Ctrl+N"))
        act_agregar.triggered.connect(self.abri_Agregar)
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
        Edita.triggered.connect(self.edita_consola_sel)
        Eliminar=QAction('Eliminar Consolas', self)
        Eliminar.triggered.connect(self.Eliminar_consola)
        Actuliza=QAction('Actualizar Tabla', self)
        Actuliza.setShortcut(QKeySequence("F5"))
        Actuliza.triggered.connect(self.Actuliza_Tabla)
        Edit.addAction(Edita)
        Edit.addAction(Eliminar)
        Edit.addSeparator()
        Edit.addAction(Actuliza)
        Action=Bar.addMenu('Action')
        cambia_indiomas =QAction("Cambia idiomas",self)
        Action.addAction(cambia_indiomas)
        sub_tema=Action.addMenu("Temas")
        self.cambio_temas={}
        for clave,etiqueta in Nombre_Temas:
            Temasw=QAction(etiqueta,self)
            Temasw.setCheckable(True)
            Temasw.setChecked(self.tema == clave)
            Temasw.triggered.connect(lambda checked=False,t=clave:self.Aplicar_tema(t))
            sub_tema.addAction(Temasw)
            self.cambio_temas[clave]=Temasw

        Help=Bar.addMenu('Help')
        Acerca=QAction("Acerca de", self)
        Help.addAction(Acerca)
    def edita_consola_sel(self):
        consola=self.Seleciona_consolas()
        if not consola:
            return
        dlg= Consola(self,consola_data=consola)
        if dlg.exec_()==QDialog.Accepted:
            d=dlg.obtener_datos()
            self.fu.editar_consola(
                consola[0],
                d["compania"],
                d["nombre_consola"],
                d["modelo"],
                d["version"],
                d["mod_estado"],
                d["puede_trasmitir"],
                d["equipo"],
                d["nota"],
            )
            self.Actuliza_Tabla()
    def Abri_Juego(self):
        consola=self.Seleciona_consolas()
        if not consola:
            return
        dlg= Juego(self,self.fu,consola)
        dlg.exec_()
    def Eliminar_consola(self):
        consola=self.Seleciona_consolas()
        if not consola:
            return
        if QMessageBox.question(self,"Eliminar Consola",f"¿Esta seguro de '{consola[2]}' y su Juegos asosiados?",
        QMessageBox.Yes | QMessageBox.No,
        QMessageBox.No,)==QMessageBox.Yes:
            self.fu.Eliminar_consola(consola[0])
            self.Actuliza_Tabla()
    def ventana1(self):
        Widget = QWidget()
        self.setCentralWidget(Widget)
        self.setWindowTitle(f"todavia no tiene nombre")
        capa1=QHBoxLayout()
        vertical1=QVBoxLayout()
        vertical1.setContentsMargins(14,14,14,14)
        vertical1.setSpacing(10)
        self.Compania =QComboBox()
        self.Compania.addItems(["Todas","Sony","Nintendo","Xbox","PC","Sega","Altari"])
        self.boton = QPushButton('+ Agregar consola')
        self.boton.clicked.connect(self.abri_Agregar)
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
        Boton_juego=QPushButton("Juegos")
        Boton_Edita=QPushButton("Editar")
        Boton_Eliminar=QPushButton("Eliminar")
        self.Compania.currentTextChanged.connect(self.Actuliza_Tabla)
        self.Buscar.textChanged.connect(self.Actuliza_Tabla)
        self.tramision.stateChanged.connect(self.Actuliza_Tabla)
        self.Tabla.doubleClicked.connect(self.Abri_Juego)

        Boton_juego.clicked.connect(self.Abri_Juego)
        Boton_Edita.clicked.connect(self.edita_consola_sel)
        Boton_Eliminar.clicked.connect(self.Eliminar_consola)
        contado=0
        self.Contador=QLabel(f"Consolas regristado: {contado}")
        acciones.addWidget(self.Contador)
        acciones.addWidget(Boton_juego)
        acciones.addWidget(Boton_Edita)
        acciones.addWidget(Boton_Eliminar)

        capa1.addWidget(self.Compania)
        capa1.addWidget(self.boton)
        capa1.addWidget(self.Buscar)
        capa1.addWidget(self.tramision)
        vertical1.addLayout(capa1)
        vertical1.addWidget(self.Tabla)
        vertical1.addLayout(acciones)
        Widget.setLayout(vertical1)
    def Actuliza_Tabla(self):
        filas=self.fu.Obtener_consola(
            filtor_companiar=self.Compania.currentText(),
            texto_busqueda=self.Buscar.text().strip(),
            solo_tramision=self.tramision.isChecked(),
        )
        self.Tabla.setRowCount(0)
        for idx,fila in enumerate(filas):
            consola_id, com,nombre,modelo,version,mod_estado,puede_tr,equipo,_ = fila
            self.Tabla.insertRow(idx)
            valores= [
                str(consola_id),
                com or "",
                nombre or "",
                modelo or "",
                version or "",
                mod_estado or "Stock",
                obtener_text("si",self.idioma) if puede_tr else obtener_text("no",self.idioma),
                equipo if puede_tr else "---",
            ]
            for col, val in enumerate(valores):
                if isinstance(val,tuple):
                    val=val[0] if val else ""
                texto= "" if val is None else str(val)
                item = QTableWidgetItem(texto)
                if  col in (0,6):
                    item.setTextAlignment(Qt.AlignCenter)
                self.Tabla.setItem(idx,col,item)
        self.Contador.setText(f"consola_regristradas: {len(filas)}")
    def abri_Agregar(self):
        dlg=Consola(self)
        if dlg.exec_() == QDialog.Accepted:
            self.fu.agregar_consola(**dlg.obtener_datos())
            self.Actuliza_Tabla()

        ##self.setStyleSheet("""QPushButton {
                    ###       border-radius: 15px;
                       #    border: none;
                        #    background-color: #2c3e50;}""")
    def Aplicar_tema(self,nombre_tema,guardar=True):
        self.tema=nombre_tema
        qss=obtener_tema(nombre_tema)
        app=QApplication.instance()
        if app is not None:
            app.setStyleSheet(qss)
        else:
            self.setStyleSheet(qss)
        if hasattr(self,"cambio_temas"):
            for clave, accion in self.cambio_temas.items():
                accion.setChecked(clave==nombre_tema)
        if guardar:
            self.fu.guardar_tema(nombre_tema)

    def Seleciona_consolas(self):
        filas=self.Tabla.currentRow()
        if filas <0:
            QMessageBox.information(self,"sin selecion","seleciona una consola de la tabla")
            return None
        consola_id= int(self.Tabla.item(filas,0).text())
        consolas =self.fu.Obtener_consola()
        return next((c for c in consolas if c[0]==consola_id),None)
App = QApplication(sys.argv)
window = MainWindow()
window.show()
App.exec_()