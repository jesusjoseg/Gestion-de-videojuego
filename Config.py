import json
import os
from encodings import utf_8

archivo_config="config.json"
config_por_Defecto={
    "rawg_api_key":"",
    "idioma":"es"
}
def cargar_config():
    if  not os.path.exists(archivo_config):
        guardar_config(config_por_Defecto)
        return config_por_Defecto.copy()

def guardar_config(nueva_Config):
    with open(archivo_config,"w",encoding="utf_8") as archivo:
        json.dump(nueva_Config,archivo,indent=4,ensure_ascii=False)
