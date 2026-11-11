from datetime import datetime

class Gasto:
    """Representa un gasto individual realizado por el usuario."""

    def __init__(self, id_gasto: int, descripcion: str, monto:float, categoria: str, fecha:str=None):
        self.id = id_gasto
        self.descripcion = descripcion
        self.monto = monto
        self.categoria = categoria
        # Si no se indica fecha, toma la fecha actual del sistema AAAA-MM-DD
        self.fecha = fecha or datetime.now().strftime("%Y-%m-%d")

    def a_diccionario(self) -> dict:
        """Convierte el objeto en diccionario para guardarlo en JSON."""
        return {
            "id": self.id,
            "descripcion": self.descripcion,
            "monto": self.monto,
            "categoria": self.categoria,
            "fecha": self.fecha
        }

    @staticmethod
    def desde_diccionario(datos: dict):
        """Crea una instancia de Gasto a partir de un diccionario."""
        return Gasto(
            id_gasto=datos["id"],
            descripcion=datos["descripcion"],
            monto=datos["monto"],
            categoria=datos["categoria"],
            fecha=datos["fecha"]
        )

    