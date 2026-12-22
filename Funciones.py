from base import Database
from Config import cargar_config,guardar_config
class Funcione:
    Estados_Progesos=["Prediente","Jugado", "Completado","Platinado","100%"]
    def __init__(self ):
        self.database = Database()
        self.confing=cargar_config()

    def agregar_consola(self, compania,nombre_consola,modelo="",version="",mod_estado="Stock",puede_trasmitir=0, equipo="",nota="",):
        with self.database.conectar() as con:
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


    def Obtener_consola(self,filtor_companiar="Todas",texto_busqueda="",solo_tramision=False):
        with self.database.conectar() as con:
            cur=con.cursor()
            query="""SELECT id,compania,Nombre_Consola,Modelo,Version,mod_estado,puede_tramitir,equipo_tramitir,nota FROM consolas WHERE 1=1"""
            params=[]
            if filtor_companiar and filtor_companiar != "Todas":
                query+= " and compania=?"
                params.append(filtor_companiar)
            if solo_tramision:
                query+= " and puede_tramitir=1"
            if texto_busqueda and texto_busqueda.strip():
                like= f"%{texto_busqueda.strip()}%"
                query+= """ AND (
                Nombre_Consola LIKE ?
                OR Modelo LIKE ?
                OR Version LIKE ?
                OR compania LIKE ?
                OR equipo_tramitir LIKE ?
                )"""
                params.extend([like, like, like ,like, like])
            query+= " ORDER BY compania, Nombre_Consola, Modelo"
            cur.execute(query,params)
            return cur.fetchall()
        print("obtener consola")

    def agregar_juego(self):
        print("agregar juegos")
    def editar_consola(self,consola_id,compania,nombre_consola,modelo="",version="",mod_estado="Stock",puede_tramitir=0,equipo="",nota=""):
        with self.database.conectar() as con:
            cur=con.cursor()
            cur.execute("""UPDATE consolas SET compania=?,Nombre_Consola=?,Modelo=?,Version=?,
            mod_estado=?,puede_tramitir=?,equipo_tramitir=?,nota=? WHERE id=?""",(
                compania.strip(),
                nombre_consola.strip(),
                modelo.strip(),
                version.strip(),
                mod_estado.strip() or "stock",
                1 if puede_tramitir else "",
                equipo.strip() if puede_tramitir else "",
                nota.strip() if nota else "",
                consola_id
            ))
            con.commit()
    def Exporta_Database(self):
        print("Exportar base de datos")
        print ("En Cvs , sql,bd, pdf")
    def Eliminar_consola(self,consola_id):
        with self.database.conectar() as con:
            cur=con.cursor()
            cur.execute("""DELETE FROM consolas WHERE id = ?""",(consola_id))
            con.commit()
    def Eliminar_juego_db(self,juego_id):
        with self.database.conectar() as con:
            cur=con.cursor()
            cur.execute("""DELETE FROM juegos WHERE id=?""",(juego_id))
            con.commit()

    def obtener_idioma(self):
        print("obtener idioma")
        return  self.confing.get("idioma","es")
    def obtner_tema(self):
        return self.confing.get("tema","kitsuneko")
    def guardar_tema(self,nombre_tema):
        self.confing["tema"]=nombre_tema
        guardar_config(self.confing)