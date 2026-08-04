# EJERCICIO 4

import numpy as np

print("Inventario inteligente")
inventario = np.random.randint(0, 201, size=(15, 8))
print("Matriz de inventario (15 productos x 8 sucursales) generada:", inventario)

total_producto = np.sum(inventario, axis=1)
total_sucursal = np.sum(inventario, axis=0)

prod_mayor = np.argmax(total_producto) + 1
suc_menor = np.argmin(total_sucursal) + 1

inventario_total = np.sum(inventario)
inventario_promedio = np.mean(inventario)

# Productos agotados: donde exista un 0 en alguna sucursal
filas_agotadas, _ = np.where(inventario == 0)
productos_agotados = np.unique(filas_agotadas) + 1 

print(f"Producto con mayor existencia (índice {prod_mayor}): {total_producto[prod_mayor-1]}")
print(f"Sucursal con menor inventario (índice {suc_menor}): {total_sucursal[suc_menor-1]}")
print(f"Inventario total: {inventario_total}")
print(f"Inventario promedio: {inventario_promedio:.2f}")
if len(productos_agotados) > 0:
    print(f"Productos agotados (con al menos una sucursal en cero): {productos_agotados}")
else:
    print("No hay productos agotados.")
