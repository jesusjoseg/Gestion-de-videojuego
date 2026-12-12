from base import Database
class Funcione:
    Estados_Progesos=["Prediente","Jugado", "Completado","Platinado","100%"]
    def __init__(self ):
        self.database = Database()

    def agregar_consola(self, compania,nombre_consola,modelo="",version="",mod_estado="Stock",puede_trasmitir=0, equipo="",nota="",):
        with self.database as con:
            cur=con.cursor()
            cur.execute("""INSERT INTO consolas(
            compania, Nombre_Consola,Modelo,Version,mod_estado,puede_tramitir,equipo_tramitir,nota) VALUES(?,?,?,?,?,?,?,?)""",
                        (compania.strip(),
                         nombre_consola.strip(),
                         modelo.strip(),
                         version.strip(),
                         mod_estado.strip() or "stock",
                         1 if puede_trasmitir else 0,
                         equipo.strip() if puede_trasmitir else "",
                         nota.strip()))
            con.commit()
            return cur.lastrowid
        print("agregar Consolas")

    def Obtener_consola(self):
        print("obtener consola")

    def agregar_juego(self):
        print("agregar juegos")

    def Exporta_Database(self):
        print("Exportar base de datos")
        print ("En Cvs , sql,bd, pdf")

    def Actulizar_Tabla(self):
        print("Actualizar Tabla")