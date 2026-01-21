"""
Servicio de Conversión de Temperatura
Contiene la lógica para convertir temperaturas.
"""

def convertir_celsius_a_fahrenheit(temperatura):
    # Obtiene el valor en Celsius desde el modelo
    grados_celsius = temperatura.obtener_celsius()

    # Conversión matemática
    grados_fahrenheit = (grados_celsius * 9 / 5) + 32

    return grados_fahrenheit
