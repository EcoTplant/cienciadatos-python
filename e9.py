# EJERCICIO 9

import numpy as np

print("Simulación financiera")
precios = np.random.uniform(50, 200, size=100)
print("Precios de 100 días generados:", precios)

promedio = np.mean(precios)
maximo = np.max(precios)
minimo = np.min(precios)

variacion = ((precios[-1] - precios[0]) / precios[0]) * 100

dias_superior_promedio = np.where(precios > promedio)[0] + 1  # +1 para día 1-indexado

print("\nResultados:")
print(f"Precio promedio: {promedio:.2f}")
print(f"Precio máximo: {maximo:.2f}")
print(f"Precio mínimo: {minimo:.2f}")
print(f"Variación porcentual: {variacion:.2f}%")
print(f"Días con precio superior al promedio: {dias_superior_promedio}")