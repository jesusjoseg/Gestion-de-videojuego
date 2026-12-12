import sqlite3

class Database:
	def __init__(self, db_file='database.db'):
		self.db_file = db_file
		self.crear_table()


	def conectar(self):
		conn = sqlite3.connect(self.db_file)
		conn.execute("""PRAGMA foreign_keys=ON""")
		return conn
	def crear_table(self):
		with self.conectar() as con:
			cur = con.cursor()
			cur.execute(""" CREATE TABLE IF NOT EXISTS consolas (
								id INTEGER PRIMARY KEY AUTOINCREMENT,
								compania TEXT NOT NULL,
								Nombre_Consola TEXT NOT NULL,
								Modelo TEXT DEFAULT '',
								Version TEXT DEFAULT '',
								mod_estado TEXT NOT NULL DEFAULT 'Stock',
								puede_tramitir INTEGER DEFAULT 0,
								equipo_tramitir TEXT DEFAULT '',
								nota TEXT DEFAULT ''
							)
						""")

			cur.execute("""
							CREATE TABLE IF NOT EXISTS Juego (
								id INTEGER PRIMARY KEY AUTOINCREMENT,
								consola_id INTEGER NOT NULL,
								consola_tramision_id INTEGER,
								Titulo TEXT NOT NULL,
								tipo_formato TEXT DEFAULT 'Juego',
								estados_progesos TEXT DEFAULT 'Pendiente',
								ruta_portada TEXT DEFAULT '',
								falta_equipo_transmision INTEGER DEFAULT 0,
								listo_para_resena INTEGER DEFAULT 0,
								resena_enviada INTEGER DEFAULT 0,
								notas TEXT DEFAULT '',
								FOREIGN KEY (consola_id) REFERENCES consolas(id) ON DELETE CASCADE,
								FOREIGN KEY (consola_tramision_id) REFERENCES consolas(id) ON DELETE SET NULL
							)
						""")

			cur.execute("""
							CREATE TABLE IF NOT EXISTS Session_jugadas (
								id INTEGER PRIMARY KEY AUTOINCREMENT,
								juego_id INTEGER NOT NULL,
								consola_id INTEGER NOT NULL,
								es_transmision INTEGER DEFAULT 0,
								fecha_sesion TEXT DEFAULT '',
								resultado_sesion TEXT DEFAULT 'Completado',
								notas TEXT DEFAULT '',
								FOREIGN KEY (juego_id) REFERENCES Juego(id) ON DELETE CASCADE,
								FOREIGN KEY (consola_id) REFERENCES consolas(id) ON DELETE CASCADE
							)
						""")

			cur.execute("""
							CREATE TABLE IF NOT EXISTS Configuracion (
								claves TEXT PRIMARY KEY,
								valor TEXT NOT NULL
							)
						""")

			cur.execute("""
							INSERT OR IGNORE INTO Configuracion (claves, valor)
							VALUES ('Idioma', 'es')
						""")
			con.commit()