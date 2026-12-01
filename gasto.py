from datetime import datetime

"""Representa un gasto individual realizado por el usuario."""   
def gasto(descripcion, cantidad, categoria, fecha=None):
    #Crea y devuelve un diccionario con los datos del gasto.
    return {
        "descripcion": descripcion,
        "cantidad": cantidad,
        "categoria": categoria,
        #Si no se indica fecha, toma la fecha actual del sistema AAAA-MM-DD
        "fecha": fecha or datetime.now().strftime("%Y-%m-%d"),
    }

    