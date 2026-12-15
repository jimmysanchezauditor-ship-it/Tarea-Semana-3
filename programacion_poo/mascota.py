# Clase Mascota: modelo para crear objetos de tipo mascota


class Mascota:
    """Representa una mascota con nombre, especie y edad."""

    def __init__(self, nombre, especie, edad):
        # Atributos de cada objeto
        self.nombre = nombre
        self.especie = especie
        self.edad = edad

    def mostrar_informacion(self):
        """Muestra los datos de la mascota."""
        print(f"Nombre : {self.nombre}")
        print(f"Especie: {self.especie}")
        print(f"Edad   : {self.edad} año(s)")

    def hacer_sonido(self):
        """Muestra el sonido de la mascota según su especie."""
        sonidos = {"perro": "Guau guau", "gato": "Miau", "pato": "Cuac cuac", "vaca": "Muuu"}
        sonido = sonidos.get(self.especie.lower(), "(sonido no registrado)")
        print(f"Sonido : {sonido}")
