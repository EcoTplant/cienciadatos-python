# EJERCICIO 5

import numpy as np

print("Sistema de producción")
produccion = np.random.randint(50, 501, size=(30, 3))
print("Matriz de producción (30 días x 3 líneas) generada:", produccion)

prod_diaria = np.sum(produccion, axis=1)
# Producción semanal: sumar bloques de 7 días (las 4 semanas completas)
# Como 30 días no es múltiplo de 7, tomamos las primeras 28 días para 4 semanas
semanas = produccion[:28].reshape(4, 7, 3)
prod_semanal = np.sum(semanas, axis=(1, 2))
prod_mensual = np.sum(produccion)

total_linea = np.sum(produccion, axis=0)
linea_mas_productiva = np.argmax(total_linea) + 1


print(f"Producción diaria (30 días): {prod_diaria}")
print(f"Producción semanal (4 semanas completas): {prod_semanal}")
print(f"Producción mensual total: {prod_mensual}")
print(f"Línea más productiva (índice {linea_mas_productiva}): {total_linea[linea_mas_productiva-1]}")