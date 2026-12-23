from datetime import datetime
import json
import os
import re
from urllib.parse import quote
from urllib.request import Request, urlopen
from base import Database
from Config import cargar_config, guardar_config


class Funcione:
    Estados_Progesos = ["Pendiente", "Jugando", "Completado", "Platinado", "100%"]

    def __init__(self):
        self.database = Database()
        self.confing = cargar_config()

    def agregar_consola(
        self,
        compania,
        nombre_consola,
        modelo="",
        version="",
        mod_estado="Stock",
        puede_trasmitir=0,
        equipo="",
        nota="",
    ):
        with self.database.conectar() as con:
            cur = con.cursor()
            cur.execute(
                """
                INSERT INTO consolas (
                    compania, Nombre_Consola, Modelo, Version, mod_estado,
                    puede_tramitir, equipo_tramitir, nota
                )
                VALUES (?, ?, ?, ?, ?, ?, ?, ?)
                """,
                (
                    compania.strip(),
                    nombre_consola.strip(),
                    modelo.strip(),
                    version.strip(),
                    mod_estado.strip() or "Stock",
                    1 if puede_trasmitir else 0,
                    equipo.strip() if puede_trasmitir else "",
                    nota.strip(),
                ),
            )
            con.commit()
            return cur.lastrowid

    def editar_consola(
        self,
        consola_id,
        compania,
        nombre_consola,
        modelo="",
        version="",
        mod_estado="Stock",
        puede_tramitir=0,
        equipo="",
        nota="",
    ):
        with self.database.conectar() as con:
            cur = con.cursor()
            cur.execute(
                """
                UPDATE consolas
                SET compania = ?, Nombre_Consola = ?, Modelo = ?, Version = ?,
                    mod_estado = ?, puede_tramitir = ?, equipo_tramitir = ?, nota = ?
                WHERE id = ?
                """,
                (
                    compania.strip(),
                    nombre_consola.strip(),
                    modelo.strip(),
                    version.strip(),
                    mod_estado.strip() or "Stock",
                    1 if puede_tramitir else 0,
                    equipo.strip() if puede_tramitir else "",
                    nota.strip() if nota else "",
                    consola_id,
                ),
            )
            con.commit()

    def Obtener_consola(self, filtor_companiar="Todas", texto_busqueda="", solo_tramision=False):
        with self.database.conectar() as con:
            cur = con.cursor()
            query = """
                SELECT id, compania, Nombre_Consola, Modelo, Version,
                       mod_estado, puede_tramitir, equipo_tramitir, nota
                FROM consolas
                WHERE 1=1
            """
            params = []
            if filtor_companiar and filtor_companiar != "Todas":
                query += " AND compania = ?"
                params.append(filtor_companiar)
            if solo_tramision:
                query += " AND puede_tramitir = 1"
            if texto_busqueda and texto_busqueda.strip():
                like = f"%{texto_busqueda.strip()}%"
                query += """
                    AND (
                        Nombre_Consola LIKE ?
                        OR Modelo LIKE ?
                        OR Version LIKE ?
                        OR compania LIKE ?
                        OR equipo_tramitir LIKE ?
                    )
                """
                params.extend([like, like, like, like, like])
            query += " ORDER BY compania, Nombre_Consola, Modelo"
            cur.execute(query, params)
            return cur.fetchall()

    def Eliminar_consola(self, consola_id):
        with self.database.conectar() as con:
            cur = con.cursor()
            cur.execute("DELETE FROM consolas WHERE id = ?", (consola_id,))
            con.commit()

    def buscar_juegos_en_otras_consolas(self, titulo, consola_actual_id):
        with self.database.conectar() as con:
            cur = con.cursor()
            cur.execute(
                """
                SELECT j.id, j.estados_progesos, c.Nombre_Consola
                FROM Juego j
                INNER JOIN consolas c ON c.id = j.consola_id
                WHERE LOWER(TRIM(j.Titulo)) = ? AND j.consola_id != ?
                """,
                (titulo.strip().lower(), consola_actual_id),
            )
            return cur.fetchall()

    def obtener_juego_por_id(self, juego_id):
        with self.database.conectar() as con:
            cur = con.cursor()
            cur.execute(
                """
                SELECT id, consola_id, consola_tramision_id, Titulo, tipo_formato,
                       estados_progesos, ruta_portada, falta_equipo_transmision, notas
                FROM Juego
                WHERE id = ?
                """,
                (juego_id,),
            )
            return cur.fetchone()

    def agregar_juego(
        self,
        consola_id,
        titulo,
        consola_tramision_id=None,
        tipo_formato="Juego",
        estados_progesos="Pendiente",
        ruta_portada="",
        falta_equipo_transmision=0,
        nota="",
    ):
        listo_resena = 1 if estados_progesos in ("Completado", "Platinado", "100%") else 0
        with self.database.conectar() as con:
            cur = con.cursor()
            cur.execute(
                """
                INSERT INTO Juego (
                    consola_id, consola_tramision_id, Titulo, tipo_formato,
                    estados_progesos, ruta_portada, falta_equipo_transmision,
                    listo_para_resena, notas
                )
                VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)
                """,
                (
                    consola_id,
                    consola_tramision_id,
                    titulo.strip(),
                    tipo_formato.strip() or "Juego",
                    estados_progesos.strip() or "Pendiente",
                    ruta_portada.strip(),
                    1 if falta_equipo_transmision else 0,
                    listo_resena,
                    nota.strip(),
                ),
            )
            con.commit()
            return cur.lastrowid

    def editar_juego(
        self,
        juego_id,
        titulo,
        consola_tramision_id=None,
        tipo_formato="Juego",
        estados_progesos="Pendiente",
        ruta_portada="",
        falta_equipo_transmision=0,
        nota="",
    ):
        listo_resena = 1 if estados_progesos in ("Completado", "Platinado", "100%") else 0
        with self.database.conectar() as con:
            cur = con.cursor()
            cur.execute(
                """
                UPDATE Juego
                SET consola_tramision_id = ?,
                    Titulo = ?,
                    tipo_formato = ?,
                    estados_progesos = ?,
                    ruta_portada = ?,
                    falta_equipo_transmision = ?,
                    listo_para_resena = ?,
                    notas = ?
                WHERE id = ?
                """,
                (
                    consola_tramision_id,
                    titulo.strip(),
                    tipo_formato.strip() or "Juego",
                    estados_progesos.strip() or "Pendiente",
                    ruta_portada.strip(),
                    1 if falta_equipo_transmision else 0,
                    listo_resena,
                    nota.strip(),
                    juego_id,
                ),
            )
            con.commit()

    def Actualiza_estados_juego(self, juego_id, nuevo_estado):
        listo = 1 if nuevo_estado in ("Completado", "Platinado", "100%") else 0
        with self.database.conectar() as con:
            cur = con.cursor()
            cur.execute(
                "UPDATE Juego SET estados_progesos = ?, listo_para_resena = ? WHERE id = ?",
                (nuevo_estado, listo, juego_id),
            )
            con.commit()

    def registrar_sesion_juego(
        self, juego_id, consola_id, es_transmision=0, resultad="Completado", nota=""
    ):
        with self.database.conectar() as con:
            cur = con.cursor()
            cur.execute(
                """
                INSERT INTO Session_jugadas (
                    juego_id, consola_id, es_transmision, fecha_sesion, resultado_sesion, notas
                )
                VALUES (?, ?, ?, ?, ?, ?)
                """,
                (
                    juego_id,
                    consola_id,
                    1 if es_transmision else 0,
                    datetime.now().strftime("%Y-%m-%d"),
                    resultad,
                    nota.strip(),
                ),
            )
            if resultad in ("Completado", "Platinado", "100%"):
                cur.execute(
                    "UPDATE Juego SET estados_progesos = ?, listo_para_resena = 1 WHERE id = ?",
                    (resultad, juego_id),
                )
            con.commit()

    def obtener_juegos_consola(self, consola_id, texto_busqueda="", estado="Todos"):
        with self.database.conectar() as con:
            cur = con.cursor()
            query = """
                SELECT j.id, j.Titulo, j.tipo_formato, j.estados_progesos,
                       j.ruta_portada, j.falta_equipo_transmision, j.listo_para_resena,
                       j.notas, COUNT(s.id) AS sesiones,
                       COALESCE(SUM(s.es_transmision), 0) AS transmisiones
                FROM Juego j
                LEFT JOIN Session_jugadas s ON s.juego_id = j.id
                WHERE (j.consola_id = ? OR j.consola_tramision_id = ?)
            """
            params = [consola_id, consola_id]
            if estado and estado != "Todos":
                query += " AND j.estados_progesos = ?"
                params.append(estado)
            if texto_busqueda and texto_busqueda.strip():
                like = f"%{texto_busqueda.strip()}%"
                query += " AND (j.Titulo LIKE ? OR j.notas LIKE ?)"
                params.extend([like, like])
            query += " GROUP BY j.id ORDER BY j.Titulo ASC"
            cur.execute(query, params)
            return cur.fetchall()

    def Eliminar_juego_db(self, juego_id):
        with self.database.conectar() as con:
            cur = con.cursor()
            cur.execute("DELETE FROM Juego WHERE id = ?", (juego_id,))
            con.commit()

    def Descargar_Portadas(self, Titulo, consola_nombre=""):
        cfg = self.confing or {}
        if not cfg.get("descargar_portada", True):
            return ""
        api_key = (cfg.get("rawg_api_key") or "").strip()
        if not api_key or not Titulo.strip():
            return ""
        carpeta = cfg.get("caperta_portada") or "portadas"
        os.makedirs(carpeta, exist_ok=True)
        try:
            url = (
                f"https://api.rawg.io/api/games?key={api_key}"
                f"&search={quote(Titulo.strip())}&page_size=5"
            )
            req = Request(url, headers={"User-Agent": "KitsunekoApp/1.0"})
            with urlopen(req, timeout=10) as resp:
                resultado = json.loads(resp.read().decode("utf-8")).get("results") or []
            if not resultado:
                return ""
            img_url = resultado[0].get("background_image") or ""
            if not img_url:
                return ""
            ext = os.path.splitext(img_url.split("?")[0])[1].lower()
            if ext not in (".png", ".jpg", ".jpeg", ".webp"):
                ext = ".jpg"
            nombre = re.sub(
                r"[^a-zA-Z0-9_-]+", "_", f"{Titulo}_{consola_nombre}".strip("_")
            ).lower()
            destino = os.path.join(carpeta, f"{nombre}{ext}")
            img_req = Request(img_url, headers={"User-Agent": "KitsunekoApp/1.0"})
            with urlopen(img_req, timeout=10) as img_resp:
                with open(destino, "wb") as f:
                    f.write(img_resp.read())
            return destino
        except Exception as exc:
            print(f"[RAWG] Error al descargar portada para '{Titulo}': {exc}")
            return ""

    def Exporta_Database(self):
        print("Exportar base de datos (CSV, SQL, BD, PDF)")

    def obtener_idioma(self):
        return self.confing.get("idioma", "es")

    def obtner_tema(self):
        return self.confing.get("tema", "kitsuneko")

    def guardar_tema(self, nombre_tema):
        self.confing["tema"] = nombre_tema
        guardar_config(self.confing)