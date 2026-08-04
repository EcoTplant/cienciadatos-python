# EJERCICIO 7

import numpy as np

print("Simulación de sensores IoT")
mediciones = np.random.uniform(0, 100, size=100)
print("Mediciones de 100 sensores generadas:", mediciones)

# Rango permitido: 20 a 80
fuera_rango = np.where((mediciones < 20) | (mediciones > 80))[0]
cantidad_criticos = len(fuera_rango)

promedio = np.mean(mediciones)
desviacion = np.std(mediciones)

print("\nResultados:")
print(f"Promedio: {promedio:.2f}")
print(f"Desviación estándar: {desviacion:.2f}")
print(f"Sensores fuera de rango (críticos): {cantidad_criticos}")
if cantidad_criticos > 0:
    print(f"Índices de sensores críticos: {fuera_rango}")
