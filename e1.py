# EJERCICIO 1

import numpy as np

print("Registro de temperaturas")
# Generar temperaturas entre 15 y 35 
temperaturas = np.random.randint(15,36, size=30)
print ("Temperaturas generadas:", temperaturas)

promedio = np.mean(temperaturas)
maximo = np.max(temperaturas)
minimo = np.min(temperaturas)
desviacion = np.std(temperaturas)
varianza = np.var(temperaturas)

dia_caluroso = np.argmax(temperaturas)
dia_frio = np.argmin(temperaturas)

print(f"Temperatura promedio: {promedio:.2f} °C")
print(f"Temperatura máxima: {maximo:} °C (día {dia_caluroso})")
print(f"Temperatura promedio: {minimo:} °C (día {dia_frio})")
print(f"Desviacón estándar: {desviacion:.2f}")
print(f"Varianza: {varianza:.2f}")