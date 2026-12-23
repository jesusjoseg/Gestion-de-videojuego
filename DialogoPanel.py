import os
from PyQt5.QtCore import Qt
from PyQt5.QtGui import QPixmap
from PyQt5.QtWidgets import (
    QCheckBox,
    QComboBox,
    QDialog,
    QFileDialog,
    QFormLayout,
    QHBoxLayout,
    QHeaderView,
    QLabel,
    QLineEdit,
    QMessageBox,
    QPushButton,
    QTableWidget,
    QTableWidgetItem,
    QTextEdit,
    QVBoxLayout,
)


class Consola(QDialog):
    def __init__(self, parent=None, consola_data=None):
        super().__init__(parent)
        self.consola_data = consola_data
        self.setWindowTitle("Editar consola" if consola_data else "Registrar consola")
        self.setMinimumSize(640, 460)
        self.VentanaRegrista()
        if consola_data:
            self.cargar_dato(consola_data)

    def VentanaRegrista(self):
        vertical1 = QVBoxLayout(self)
        form = QFormLayout()
        capa1 = QHBoxLayout()

        self.Compania = QComboBox()
        self.Compania.addItems([
            "---Selecciona Compañía---",
            "Sony",
            "Nintendo",
            "Microsoft",
            "Sega",
            "Atari",
            "PC",
            "Otro",
        ])
        self.NombreConsola = QLineEdit()
        self.NombreConsola.setPlaceholderText("Ej. PS2, GameCube, Wii, PS3, PS4, PS5, Switch, PS Vita")
        self.Modelo = QLineEdit()
        self.Modelo.setPlaceholderText("Ej. Slim, Super Slim, Fat, Lite, OLED")
        self.Version = QLineEdit()
        self.Version.setPlaceholderText("Ej. 9.00, 12.00, OPL")
        self.Mod = QLineEdit()
        self.Mod.setPlaceholderText("Ej. HEN, CFW, CHIP, HENkaku, OPL")
        self.tramiti = QCheckBox()
        self.tramiti.stateChanged.connect(self.equipos)
        self.Equipo = QLineEdit()
        self.Equipo.setPlaceholderText("Ej. Capturadora HDMI, Elgato, AV2HDMI")
        self.Equipo.setEnabled(False)
        self.Nota = QTextEdit()
        self.Nota.setMaximumHeight(75)
        self.Nota.setMinimumHeight(75)
        self.Nota.setPlaceholderText("Notas de actualización, detalles de funcionamiento...")

        form.addRow(QLabel("Compañía *:"), self.Compania)
        form.addRow(QLabel("Nombre *:"), self.NombreConsola)
        form.addRow(QLabel("Modelo:"), self.Modelo)
        form.addRow(QLabel("Versión:"), self.Version)
        form.addRow(QLabel("MOD:"), self.Mod)
        form.addRow(QLabel("Sirve para transmitir:"), self.tramiti)
        form.addRow(QLabel("Equipo:"), self.Equipo)
        form.addRow(QLabel("Notas:"), self.Nota)
        vertical1.addLayout(form)

        capa1.addStretch()
        btn_cancelar = QPushButton("Cancelar")
        btn_guardar = QPushButton("Guardar")
        btn_cancelar.clicked.connect(self.reject)
        btn_guardar.clicked.connect(self.validar)
        btn_guardar.setDefault(True)
        capa1.addWidget(btn_cancelar)
        capa1.addWidget(btn_guardar)
        vertical1.addLayout(capa1)

    def equipos(self, estado):
        activo = bool(estado)
        self.Equipo.setEnabled(activo)
        if not activo:
            self.Equipo.clear()

    def cargar_dato(self, d):
        _, compania, nombre, modelo, version, mod_estado, puede_tr, equipo, nota = d
        idx = self.Compania.findText(compania)
        if idx >= 0:
            self.Compania.setCurrentIndex(idx)
        self.NombreConsola.setText(nombre or "")
        self.Modelo.setText(modelo or "")
        self.Version.setText(version or "")
        self.Mod.setText(mod_estado or "Stock")
        self.tramiti.setChecked(bool(puede_tr))
        self.Equipo.setText(equipo or "")
        self.Nota.setPlainText(nota or "")

    def validar(self):
        if not self.NombreConsola.text().strip():
            QMessageBox.warning(self, "Campo requerido", "Escribe el nombre de la consola.")
            return
        self.accept()

    def obtener_datos(self):
        puede = 1 if self.tramiti.isChecked() else 0
        return {
            "compania": self.Compania.currentText().strip(),
            "nombre_consola": self.NombreConsola.text().strip(),
            "modelo": self.Modelo.text().strip(),
            "version": self.Version.text().strip(),
            "mod_estado": self.Mod.text().strip() or "Stock",
            "puede_trasmitir": puede,
            "equipo": self.Equipo.text().strip() if puede else "",
            "nota": self.Nota.toPlainText().strip(),
        }


class AgregarJuegoDialogo(QDialog):
    def __init__(self, parent, funciones, consola_actual, juego_data=None):
        super().__init__(parent)
        self.fu = funciones
        self.consola_actual = consola_actual
        self.juego_data = juego_data
        self.setWindowTitle(
            f"Editar juego — {consola_actual[2]}"
            if juego_data
            else f"Agregar juego en {consola_actual[2]}"
        )
        self.setMinimumWidth(460)
        self.arma_ui()
        if self.juego_data:
            self.cargar_juego(self.juego_data)

    def arma_ui(self):
        layout = QVBoxLayout(self)
        form = QFormLayout()

        self.Titulo = QLineEdit()
        self.Titulo.setPlaceholderText("Título del juego")

        self.Formato = QComboBox()
        self.Formato.addItems(["Juego", "Instalador PKG/ISO", "Digital", "Físico"])

        self.Estado = QComboBox()
        self.Estado.addItems(["Pendiente", "Jugando", "Completado", "Platinado", "100%"])

        self.consola = QComboBox()
        self.consola.addItem("Misma consola / Ninguna", None)
        for c in self.fu.Obtener_consola(solo_tramision=True):
            self.consola.addItem(f"{c[2]} ({c[3] or c[1]})", c[0])

        self.falta = QCheckBox("Falta equipo para transmisión")
        if not self.consola_actual[6]:
            self.falta.setChecked(True)

        fila_portada = QHBoxLayout()
        self.textPortada = QLineEdit()
        self.textPortada.setPlaceholderText("Ruta de portada local (opcional)")
        botonPortada = QPushButton("Buscar...")
        botonPortada.clicked.connect(self.elegir_porta)
        fila_portada.addWidget(self.textPortada)
        fila_portada.addWidget(botonPortada)

        self.nota = QTextEdit()
        self.nota.setMaximumHeight(70)

        form.addRow(QLabel("Título *:"), self.Titulo)
        form.addRow(QLabel("Formato:"), self.Formato)
        form.addRow(QLabel("Estado:"), self.Estado)
        form.addRow(QLabel("Transmitir desde:"), self.consola)
        form.addRow(QLabel(""), self.falta)
        form.addRow(QLabel("Portada:"), fila_portada)
        form.addRow(QLabel("Notas:"), self.nota)
        layout.addLayout(form)

        botones = QHBoxLayout()
        botones.addStretch()
        btn_cancelar = QPushButton("Cancelar")
        btn_guardar = QPushButton("Guardar cambios" if self.juego_data else "Guardar")
        btn_cancelar.clicked.connect(self.reject)
        btn_guardar.clicked.connect(self.guardar)
        botones.addWidget(btn_cancelar)
        botones.addWidget(btn_guardar)
        layout.addLayout(botones)

    def cargar_juego(self, datos):
        _, _, consola_tramision_id, titulo, formato, estado, portada, falta, notas = datos
        self.Titulo.setText(titulo or "")
        self.Formato.setCurrentText(formato or "Juego")
        self.Estado.setCurrentText(estado or "Pendiente")
        self.textPortada.setText(portada or "")
        self.falta.setChecked(bool(falta))
        self.nota.setPlainText(notas or "")
        indice = self.consola.findData(consola_tramision_id)
        if indice >= 0:
            self.consola.setCurrentIndex(indice)

    def elegir_porta(self):
        ruta, _ = QFileDialog.getOpenFileName(
            self, "Selecciona portada", "", "Imágenes (*.png *.jpg *.jpeg *.webp)"
        )
        if ruta:
            self.textPortada.setText(ruta)

    def guardar(self):
        titulo = self.Titulo.text().strip()
        if not titulo:
            QMessageBox.warning(self, "Campo requerido", "Escribe el título del juego.")
            return

        if not self.juego_data and hasattr(self.fu, "buscar_juegos_en_otras_consolas"):
            duplicados = self.fu.buscar_juegos_en_otras_consolas(titulo, self.consola_actual[0])
            if duplicados:
                detalle = "\n".join(f"- {d[2]} ({d[1]})" for d in duplicados)
                respuesta = QMessageBox.question(
                    self,
                    "Juego ya registrado",
                    f"'{titulo}' ya existe en:\n{detalle}\n\n¿Agregarlo también aquí?",
                    QMessageBox.Yes | QMessageBox.No,
                    QMessageBox.No,
                )
                if respuesta != QMessageBox.Yes:
                    return

        ruta_portada = self.textPortada.text().strip()
        if not ruta_portada and hasattr(self.fu, "Descargar_Portadas"):
            ruta_portada = self.fu.Descargar_Portadas(titulo, self.consola_actual[2])

        datos = {
            "titulo": titulo,
            "consola_tramision_id": self.consola.currentData(),
            "tipo_formato": self.Formato.currentText(),
            "estados_progesos": self.Estado.currentText(),
            "ruta_portada": ruta_portada,
            "falta_equipo_transmision": 1 if self.falta.isChecked() else 0,
            "nota": self.nota.toPlainText().strip(),
        }

        try:
            if self.juego_data:
                self.fu.editar_juego(self.juego_data[0], **datos)
            else:
                self.fu.agregar_juego(consola_id=self.consola_actual[0], **datos)
        except Exception as error:
            QMessageBox.critical(self, "Error al guardar", f"No se pudo guardar el juego:\n{error}")
            return

        self.accept()


class Juego(QDialog):
    def __init__(self, parent, funciones, consola_actual):
        super().__init__(parent)
        self.fu = funciones
        self.consola_actual = consola_actual
        self.setWindowTitle(f"Juegos — {consola_actual[2]}")
        self.setMinimumWidth(860)
        self.resize(980, 560)
        self._armar_ui()
        self.cargar_juegos()

    def _armar_ui(self):
        layout = QVBoxLayout(self)

        sup = QHBoxLayout()
        btn_nuevo = QPushButton("+ Agregar juego")
        btn_nuevo.clicked.connect(self._abrir_agregar)

        self.cmb_filtro_estado = QComboBox()
        self.cmb_filtro_estado.addItems(["Todos", "Pendiente", "Jugando", "Completado", "Platinado", "100%"])
        self.cmb_filtro_estado.currentTextChanged.connect(self.cargar_juegos)

        self.txt_buscar = QLineEdit()
        self.txt_buscar.setPlaceholderText("Buscar juego...")
        self.txt_buscar.textChanged.connect(self.cargar_juegos)

        sup.addWidget(btn_nuevo)
        sup.addWidget(QLabel("Estado:"))
        sup.addWidget(self.cmb_filtro_estado)
        sup.addWidget(self.txt_buscar, stretch=1)
        layout.addLayout(sup)

        centro = QHBoxLayout()
        self.tabla = QTableWidget(0, 7)
        self.tabla.setHorizontalHeaderLabels([
            "ID", "Título", "Formato", "Estado", "Listo Reseña", "Sesiones", "Portada"
        ])
        self.tabla.setSelectionBehavior(QTableWidget.SelectRows)
        self.tabla.setSelectionMode(QTableWidget.SingleSelection)
        self.tabla.setEditTriggers(QTableWidget.NoEditTriggers)
        self.tabla.horizontalHeader().setSectionResizeMode(QHeaderView.Stretch)
        self.tabla.setColumnHidden(0, True)
        self.tabla.setColumnHidden(6, True)
        self.tabla.itemSelectionChanged.connect(self._ver_portada)
        self.tabla.doubleClicked.connect(self._editar_juego)
        centro.addWidget(self.tabla, stretch=3)

        self.lbl_portada = QLabel("Sin portada")
        self.lbl_portada.setFixedSize(210, 270)
        self.lbl_portada.setAlignment(Qt.AlignCenter)
        centro.addWidget(self.lbl_portada)
        layout.addLayout(centro)

        inf = QHBoxLayout()
        self.cmb_marcar = QComboBox()
        self.cmb_marcar.addItems(["Completado", "Platinado", "100%", "Jugando", "Pendiente"])

        btn_marcar = QPushButton("Cambiar estado")
        btn_marcar.clicked.connect(self._cambiar_estado)

        btn_sesion = QPushButton("+ Registrar partida / stream")
        btn_sesion.clicked.connect(self._registrar_sesion)

        btn_editar = QPushButton("Editar")
        btn_editar.clicked.connect(self._editar_juego)

        btn_eliminar = QPushButton("Eliminar")
        btn_eliminar.clicked.connect(self._eliminar)

        inf.addWidget(self.cmb_marcar)
        inf.addWidget(btn_marcar)
        inf.addStretch()
        inf.addWidget(btn_sesion)
        inf.addWidget(btn_editar)
        inf.addWidget(btn_eliminar)
        layout.addLayout(inf)

    def _juego_id_sel(self):
        fila = self.tabla.currentRow()
        if fila < 0:
            return None
        return int(self.tabla.item(fila, 0).text())

    def cargar_juegos(self):
        filas = self.fu.obtener_juegos_consola(
            consola_id=self.consola_actual[0],
            texto_busqueda=self.txt_buscar.text().strip(),
            estado=self.cmb_filtro_estado.currentText(),
        )
        self.tabla.setRowCount(0)
        for idx, f in enumerate(filas):
            self.tabla.insertRow(idx)
            valores = [
                str(f[0]),
                str(f[1] or ""),
                str(f[2] or ""),
                str(f[3] or ""),
                "Sí" if f[6] else "No",
                f"{f[8]} ({f[9]} tr)",
                str(f[4] or ""),
            ]
            for col, val in enumerate(valores):
                item = QTableWidgetItem(val)
                if col in (0, 3, 4, 5):
                    item.setTextAlignment(Qt.AlignCenter)
                self.tabla.setItem(idx, col, item)

        if self.tabla.rowCount() > 0:
            self.tabla.selectRow(0)
        else:
            self._ver_portada()

    def _ver_portada(self):
        fila = self.tabla.currentRow()
        if fila < 0:
            self.lbl_portada.setPixmap(QPixmap())
            self.lbl_portada.setText("Sin portada")
            return

        item_portada = self.tabla.item(fila, 6)
        ruta_raw = item_portada.text().strip() if item_portada else ""
        if not ruta_raw:
            self.lbl_portada.setPixmap(QPixmap())
            self.lbl_portada.setText("Sin portada")
            return

        base_dir = os.path.dirname(os.path.abspath(__file__))
        nombre_archivo = os.path.basename(os.path.normpath(ruta_raw))
        candidatas = [
            os.path.normpath(ruta_raw),
            os.path.normpath(os.path.join(base_dir, ruta_raw)),
            os.path.normpath(os.path.join(base_dir, "portadas", nombre_archivo)),
        ]

        for ruta in candidatas:
            if os.path.isfile(ruta):
                pix_original = QPixmap(ruta)
                print(
                    "[PORTADA]",
                    fila,
                    ruta,
                    "isNull=",
                    pix_original.isNull(),
                    "size=",
                    pix_original.size(),
                )
                if not pix_original.isNull():
                    pix = pix_original.scaled(
                        self.lbl_portada.size(),
                        Qt.KeepAspectRatio,
                        Qt.SmoothTransformation,
                    )
                    self.lbl_portada.setText("")
                    self.lbl_portada.setPixmap(pix)
                    return

        self.lbl_portada.setPixmap(QPixmap())
        self.lbl_portada.setText("Sin portada")

    def _abrir_agregar(self):
        dlg = AgregarJuegoDialogo(self, self.fu, self.consola_actual)
        if dlg.exec_() == QDialog.Accepted:
            self.cargar_juegos()

    def _editar_juego(self):
        jid = self._juego_id_sel()
        if jid is None:
            QMessageBox.information(self, "Selecciona un juego", "Elige un juego primero.")
            return
        datos = self.fu.obtener_juego_por_id(jid)
        if not datos:
            return
        dlg = AgregarJuegoDialogo(self, self.fu, self.consola_actual, juego_data=datos)
        if dlg.exec_() == QDialog.Accepted:
            self.cargar_juegos()

    def _cambiar_estado(self):
        jid = self._juego_id_sel()
        if jid is None:
            QMessageBox.information(self, "Selecciona un juego", "Elige un juego primero.")
            return
        self.fu.Actualiza_estados_juego(jid, self.cmb_marcar.currentText())
        self.cargar_juegos()

    def _registrar_sesion(self):
        jid = self._juego_id_sel()
        if jid is None:
            QMessageBox.information(self, "Selecciona un juego", "Elige un juego primero.")
            return
        es_tr = (
            QMessageBox.question(
                self, "Sesión", "¿Fue transmisión?", QMessageBox.Yes | QMessageBox.No, QMessageBox.No
            )
            == QMessageBox.Yes
        )
        self.fu.registrar_sesion_juego(
            juego_id=jid,
            consola_id=self.consola_actual[0],
            es_transmision=1 if es_tr else 0,
            resultad=self.cmb_marcar.currentText(),
        )
        self.cargar_juegos()

    def _eliminar(self):
        jid = self._juego_id_sel()
        if jid is None:
            return
        if (
            QMessageBox.question(
                self, "Eliminar", "¿Eliminar este juego?", QMessageBox.Yes | QMessageBox.No
            )
            == QMessageBox.Yes
        ):
            self.fu.Eliminar_juego_db(jid)
            self.cargar_juegos()