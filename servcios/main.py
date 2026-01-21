"""
Programa: Conversor de Temperatura
Descripción:
Convierte una temperatura de grados Celsius a Fahrenheit
utilizando modelos y servicios en Python.
"""

from modelos import Temperatura
from servicios import convertir_celsius_a_fahrenheit


def main():
    # Entrada de datos (string)
    entrada_usuario = input("Ingrese la temperatura en grados Celsius: ")

    # Conversión de string a float
    temperatura_celsius = float(entrada_usuario)

    # Creación del modelo
    temperatura = Temperatura(temperatura_celsius)

    # Llamada al servicio
    temperatura_fahrenheit = convertir_celsius_a_fahrenheit(temperatura)

    # Tipo de dato boolean
    es_temperatura_alta = temperatura_fahrenheit > 86

    # Salida de resultados
    print("Temperatura en Celsius:", temperatura.obtener_celsius())
    print("Temperatura en Fahrenheit:", temperatura_fahrenheit)

    if es_temperatura_alta:
        print("La temperatura es considerada alta.")
    else:
        print("La temperatura no es considerada alta.")


# Ejecución del programa
main()
