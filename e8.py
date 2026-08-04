# EJERCICIO 8

import numpy as np

print("Encuesta nacional")
edades = np.random.randint(18, 81, size=500)
print("Edades de 500 personas generadas:", edades)

promedio = np.mean(edades)
mediana = np.median(edades)

# Cálculo de moda: encontrar el valor más frecuente con unique
valores, conteos = np.unique(edades, return_counts=True)
moda = valores[np.argmax(conteos)]

maximo = np.max(edades)
minimo = np.min(edades)
mayores_edad = np.sum(edades >= 18)  # todos

print("\nResultados:")
print(f"Promedio: {promedio:.2f}")
print(f"Mediana: {mediana}")
print(f"Moda: {moda}")
print(f"Edad máxima: {maximo}")
print(f"Edad mínima: {minimo}")
print(f"Cantidad de mayores de edad: {mayores_edad}")