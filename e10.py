# EJERCICIO 10

import numpy as np

print("Dashboard estadístic")

def obtener_entero_positivo(mensaje):
    """Solicita un entero positivo al usuario, con validación."""
    while True:
        try:
            valor = int(input(mensaje))
            if valor > 0:
                return valor
            else:
                print("Debe ser un número entero positivo.")
        except ValueError:
            print("Entrada inválida. Ingrese un número entero.")

filas = obtener_entero_positivo("Ingrese el número de filas: ")
columnas = obtener_entero_positivo("Ingrese el número de columnas: ")

matriz = np.random.randint(0, 101, size=(filas, columnas))
print(f"Matriz de {filas}x{columnas} generada.")

reporte = {
    "Dimensión": matriz.shape,
    "Número de filas": filas,
    "Número de columnas": columnas,
    "Total de datos": matriz.size,
    "Máximo": np.max(matriz),
    "Mínimo": np.min(matriz),
    "Promedio": np.mean(matriz),
    "Mediana": np.median(matriz),
    "Varianza": np.var(matriz),
    "Desviación estándar": np.std(matriz)
}

print("\n REPORTE ESTADÍSTICO")
for clave, valor in reporte.items():
    if isinstance(valor, float):
        print(f"{clave}: {valor:.2f}")
    else:
        print(f"{clave}: {valor}")