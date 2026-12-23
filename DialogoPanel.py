import sys
import os
from datetime import datetime
from PyQt5.QtCore import Qt
from PyQt5.QtGui import QPixmap
from PyQt5.QtWidgets import (QWidget, QMessageBox, QLineEdit, QCheckBox, QVBoxLayout,
                             QHBoxLayout, QLabel, QComboBox,QPushButton, QDialog,QFileDialog,
                             QFormLayout,QHeaderView,QTableWidget,QTableWidgetItem,
                             QTextEdit)
from Config import cargar_config,guardar_config

class Consola(QDialog):
    def __init__(self,parent=None,consola_data=None):
        super().__init__(parent)
        self.consola_data=consola_data
        self.setWindowTitle("Editar consola"if consola_data else "Regristar consola")
        self.setMinimumSize(860,640)
        self.VentanaRegrista()
        if consola_data:
            self.cargar_dato(consola_data)
    def VentanaRegrista(self):
        vertical1 = QVBoxLayout(self)
        form =QFormLayout()
        capa1=QHBoxLayout()
        self.Label1 = QLabel("Companias")
        self.Compania=QComboBox()
        self.Compania.addItems(["---Seleciona Companias---","Sony","Nintendo","Microsoft","Sega", "Atari","PC","Otro"])
        self.NombreConsola=QLineEdit()
        self.NombreConsola.setPlaceholderText("EJ. PS2, Gamecube,wii, PS3, PS4, PS5, Switch, PS Vita")
        self.Modelo=QLineEdit()
        self.Modelo.setPlaceholderText("EJ. slim, super slim,fat, lite,OLED")
        self.Version=QLineEdit()
        self.Version.setPlaceholderText("EJ. 9.00, 12.00, OPL")
        self.Mod=QLineEdit()
        self.Mod.setPlaceholderText("EJ. HEN,CFW,CHIP,HENKAKU OPL")
        self.tramiti=QCheckBox()
        self.tramiti.stateChanged.connect(self.equipos)
        self.Equipo=QLineEdit()
        self.Equipo.setPlaceholderText("EJ. Capturadora  HDMI, Elgato, AV2HDMI")
        self.Equipo.setEnabled(False)
        self.Nota=QTextEdit()
        self.Nota.setMaximumHeight(75)
        self.Nota.setMinimumHeight(75)
        self.Nota.setPlaceholderText("Notas de actualizacion , detalles de funcionanmiento ")
        form.addRow(QLabel("Companias *:"),self.Compania)
        form.addRow(QLabel("Nombre *:"),self.NombreConsola)
        form.addRow(QLabel("Modelo *:"),self.Modelo)
        form.addRow(QLabel("Version *:"),self.Version)
        form.addRow(QLabel("Mod *:"),self.Mod)
        form.addRow(QLabel("Is tras"), self.tramiti)
        form.addRow(QLabel("Equipo *:"),self.Equipo)
        form.addRow(QLabel("Nota *:"),self.Nota)
        vertical1.addLayout(form)
        capa1.addStretch()
        btn_cancelar=QPushButton("Cancelar")
        btn_cancelar.clicked.connect(self.reject)
        btn_guardar=QPushButton("Guardar")
        btn_guardar.clicked.connect(self.validar)
        btn_guardar.setDefault(True)
        capa1.addWidget(btn_cancelar)
        capa1.addWidget(btn_guardar)
        vertical1.addLayout(capa1)
    def equipos(self, estado):
        activos =bool(estado)
        self.Equipo.setEnabled(activos)
        if not activos:
            self.Equipo.clear()
    def cargar_dato(self,d):
        _,compania,nombre,modelo,version,mod_estado,puede_tr,equipo,nota=d
        idx=self.Compania.findText(compania)
        if idx>=0:
            self.Compania.setCurrentIndex(idx)
        self.NombreConsola.setText(nombre or "")
        self.Modelo.setText(modelo or "")
        self.Version.setText(version or "")
        idx_mod=self.Mod.findText(mod_estado or "stock")
        if idx_mod>=0:
            self.Mod.setCurrentIndex(idx_mod)
        self.tramiti.setChecked(bool(puede_tr))
        self.Equipo.setText(equipo or "")
        self.Nota.setPlainText(nota or "")
    def validar(self):
        if not self.NombreConsola.text().strip():
            QMessageBox.warning(self,"Campo requerido","Escribe el nombre de la consola")
            return
        self.accept()

    def obtener_datos(self):
        puede =1 if self.tramiti.isChecked() else 0
        return {
            "compania":self.Compania.currentText().strip(),
            "nombre_consola":self.NombreConsola.text().strip(),
            "modelo":self.Modelo.text().strip(),
            "version":self.Version.text().strip(),
            "mod_estado":self.Mod.text().strip(),
            "puede_trasmitir":puede,
            "equipo":self.Equipo.text().strip() if puede else "",
            "nota":self.Nota.toPlainText().strip(),
        }
class AgregarJuegoDialogo(QDialog):
    def __init__(self,parent,funciones,consola_actual):
        super().__init__(parent)
        self.fu= funciones
        self.consola_actual=consola_actual
        self.setWindowTitle(f"Agregar Juego en{consola_actual[2]}")
        self.setMinimumWidth(450)
        self.arma_ui()

    def arma_ui(self):
        layout=QVBoxLayout()
        form =QFormLayout()
        self.Titulo=QLineEdit()
        self.Titulo.setPlaceholderText("Titulo del Juego")
        self.Formato=QComboBox()
        self.Formato.addItems(["Juego","Instalador PKG/ISO","Digital","Fisico"])
        self.Estado=QComboBox()
        self.Estado.addItems(["Prediente","Jugando","Completado","Platinado","100%"])
        self.consola=QComboBox()
        self.consola.addItems(["Misma Consola/Niguna",None])
        for c in self.fu.Obtener_consola(solo_tramision=True):
            self.consola.addItem(f"{c[2]}({c[3]} or {c[1]})",c[0])
        self.falta=QCheckBox("Falta Equipo para tramision")
        if not self.consola_actual[6]:
            self.falta.setChecked(True)
        fila_portada=QHBoxLayout()
        self.textPortada=QLineEdit()
        self.textPortada.setPlaceholderText("Ruta de portada Local (Opcional)")
        botonPortada=QPushButton("Buscar...")
        botonPortada.clicked.connect(self.elegir_portada)
        fila_portada.addWidget(self.textPortada)
        fila_portada.addWidget(botonPortada)
        self.nota=QTextEdit()
        self.nota.setMaximumHeight(70)
        form.addRow(QLabel("Titulo *:"),self.Titulo)
        form.addRow(QLabel("Formato:"),self.Formato)
        form.addRow(QLabel("Estado:"),self.Estado)
        form.addRow(QLabel("Trasmitir desde :"),self.consola)
        form.addRow(QLabel(""), self.falta)
        form.addRow(QLabel("Portada:"),fila_portada)
        form.addRow(QLabel("Notas:"),self.nota)
        layout.addLayout(form)
        botones = QHBoxLayout()
        botones.addStretch()
        btn_cancelar = QPushButton("Cancelar")
        btn_guardar = QPushButton("Guardar")
        btn_cancelar.clicked.connect(self.reject)
        btn_guardar.clicked.connect(self.guardar)
        botones.addWidget(btn_cancelar)
        botones.addWidget(btn_guardar)
        layout.addLayout(botones)
    def elegir_porta(self):
        ruta, _=QFileDialog.getOpenFileName(self, "Seleciona Portadas","","Imagenes(*.png,*.jpg,*.jpeg,*.webp)")
        if ruta: self.textPortada.setText(ruta)

    def guardar(self):
        titulo = self.Titulo.text().strip()
        if not titulo:
            QMessageBox.warning(self, "Campo requerido", "Escribe el título del juego.")
            return

        duplicados = self.fu.buscar_juego_en_otras_consolas(titulo, self.consola_actual[0])
        if duplicados:
            detalle = "\n".join(f"- {d[2]} ({d[1]})" for d in duplicados)
            if QMessageBox.question(
                    self,
                    "Juego ya registrado",
                    f"'{titulo}' ya existe en:\n{detalle}\n\n¿Agregarlo también aquí?",
                    QMessageBox.Yes | QMessageBox.No,
                    QMessageBox.No,
            ) != QMessageBox.Yes:
                return

        ruta_portada = self.textPortada.text().strip()
        if not ruta_portada and hasattr(self.fu, "descargar_portada_rawg"):
            ruta_portada = self.fu.descargar_portada_rawg(titulo, self.consola_actual[2])

        self.fu.agregar_juego(
            consola_id=self.consola_actual[0],
            titulo=titulo,
            consola_tramision_id=self.consola.currentData(),
            tipo_formato=self.Formato.currentText(),
            estados_progesos=self.Estado.currentText(),
            ruta_portada=ruta_portada,
            falta_equipo_transmision=1 if self.falta.isChecked() else 0,
            nota=self.nota.toPlainText().strip(),
        )
        self.accept()
class Juego(QDialog):
    def __init__(self,parent,funciones,consola_actual):
        super().__init__(parent)
