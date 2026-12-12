traduciones={
    "es":{
        "titulo_app":"",
        "boton_gurdar":"Guardar",
        "Pestaña_consola":"Consolas",
    },
    "en":{
        "titulo_app":"",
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
    return traduciones.get(idioma),traduciones["es"].get(clave, clave)