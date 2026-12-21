import json
import os


archivo_config="config.json"
config_por_Defecto={
    "rawg_api_key":"",
    "idioma":"es",
    "tema":"kitsuneko",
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
    config["tema"]=datos.get("tema") or config_por_Defecto["tema"]
    config["ruta_db"]= datos.get("ruta_db","database.db")
    config["caperta_portada"]=(datos.get("caperta_portada")or datos.get("caperta_portada") or "portadas")
    config["descargar_portada"] = bool(datos.get("descargar_portada",True))
    os.makedirs(config["caperta_portada"],exist_ok=True)
    return config


def guardar_config(nueva_Config):
    config_final = config_por_Defecto.copy()
    config_final.update(nueva_Config)
    os.makedirs(config_final["caperta_portada"], exist_ok=True)
    with open(archivo_config, "w", encoding="utf-8") as archivo:
        json.dump(config_final, archivo, indent=4, ensure_ascii=False)