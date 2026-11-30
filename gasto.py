from datetime import datetime

"""Representa un gasto individual realizado por el usuario."""   
def crear_gasto(descripcion, cantidad, categoria, fecha:str=None):
    
    return {
        "descripcion": descripcion,
        "cantidad": cantidad,
        "categoria": categoria,
        """Si no se indica fecha, toma la fecha actual del sistema AAAA-MM-DD"""
        "fecha": fecha or datetime.now().strftime("%Y-%m-%d"),
    }

    