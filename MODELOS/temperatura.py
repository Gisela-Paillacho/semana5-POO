"""
Modelo Temperatura
Representa una temperatura en grados Celsius.
"""

class Temperatura:
    def __init__(self, grados_celsius):
        # Atributo de tipo float
        self.grados_celsius = grados_celsius

    def obtener_celsius(self):
        return self.grados_celsius
