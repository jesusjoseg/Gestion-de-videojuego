import json
import os


archivo_config="config.json"
config_por_Defecto={
    "rawg_api_key":"",
    "idioma":"es",
    "ruta_db":"database.db",
    "caperta_portada":"portadas",
    "descargar_portada":True
}
def cargar_config():
    if  not os.path.exists(archivo_config):
        guardar_config(config_por_Defecto)
        return config_por_Defecto.copy()
    try:
        with open(archivo_config, "r",encoding="utf-8") as archivo:
            datos=json.load(archivo)
    except Exception as e:
        datos={}
    config= config_por_Defecto.copy()
    config["rawg_api_key"]=datos.get("rawg_api_key","")
    config["idioma"]=datos.get("idioma") or datos.get("idiomas") or "es"


def guardar_config(nueva_Config):
    with open(archivo_config,"w",encoding="utf_8") as archivo:
        json.dump(nueva_Config,archivo,indent=4,ensure_ascii=False)
