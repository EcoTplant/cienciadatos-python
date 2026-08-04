# EJERCICIO 3

import numpy as np

print("Análisis académico")
notas = np.random.randint(0, 101, size=(40,5))
print("Matriz de notas (40 estudiantes x 5 asignaturas):", notas)

promedio_estudiante = np.mean(notas,axis=1)
promedio_asignatura = np.mean(notas, axis=0)

mejor_estudiante = np.argmax(promedio_estudiante) + 1
peor_estudiante = np.argmin(promedio_estudiante) + 1

# Aprobados con nota >=60 en todas las asignaturas
aprobados = np.sum(promedio_estudiante >= 60)
reprobados = 40 - aprobados

print(f"Promedio por estudiante: {promedio_estudiante}")
print(f"Promedio por asignatura: {promedio_asignatura}")
print(f"Mejor estudiante (índice {mejor_estudiante}) con promedio: {promedio_estudiante[mejor_estudiante-1]:.2f}")
print(f"Peor estudiante (índice {peor_estudiante}) con promedio: {promedio_estudiante[peor_estudiante-1]:.2f}")
print(f"Cantidad de aprobados: {aprobados}")
print(f"Cantidad de reprobados: {reprobados}")