# EJERCICIO 2

import numpy as np

print("Matriz de ventas")
ventas = np.random.randint(100,5001, size=(12,6))
print("Matriz de ventas (12 vendedores x 6 meses):", ventas)

total_vendedor = np.sum(ventas,axis=1) # Suma por filas
total_mes = np. sum(ventas, axis=0) # Suma por columnas
promedio_mensual = np.mean(ventas, axis=0)

mejor_vendedor = np.argmax(total_vendedor) + 1
peor_vendedor = np.argmin(total_vendedor) + 1

print(f"Venta total por vendedor: {total_vendedor}")
print(f"Venta total por mes: {total_mes}")
print(f"Promedio mensual: {promedio_mensual}")
print(f"Mejor vendedor (índice {mejor_vendedor}) con total: {total_vendedor[mejor_vendedor-1]}")
print(f"Peor vendedor (índice {peor_vendedor}) con total: {total_vendedor[peor_vendedor-1]}")