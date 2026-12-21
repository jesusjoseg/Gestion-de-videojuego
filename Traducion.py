traduciones={
    "es":{
        "titulo_app":"",
        "boton_gurdar":"Guardar",
        "si":"si",
        "no":"no",
        "Pestaña_consola":"Consolas",
    },
    "en":{
        "titulo_app":"",
        "si":"yes",
        "no":"no",
        "boton_gurdar":"Save",
    },
    "it":{
        "titulo_app":"",
    },
    "jp":{
        "titulo_app":"",
    },
    "zh":{
        "titulo_app":"",
    }
}
def obtener_text(clave, idioma="es"):
    dicc = traduciones.get(idioma, traduciones["es"])
    if clave in dicc:
        return dicc[clave]
    return traduciones["es"].get(clave, clave)