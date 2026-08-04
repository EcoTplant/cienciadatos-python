# cienciadatos-python

# Funciones investigadas
1. numpy.argmax()

¿Qué hace?
Devuelve los índices del valor máximo a lo largo de un eje específico. Si el arreglo es unidimensional, retorna la posición del primer elemento máximo.

Sintaxis:

```python
numpy.argmax(a, axis=None, out=None)
```

· a: Arreglo de entrada.
· axis: Eje sobre el cual operar. Si es None, el arreglo se aplana.

Ejemplo:

```python
import numpy as np
arr = np.array([3, 1, 7, 2, 7])
print(np.argmax(arr)) # Salida: 2 (primer 7 en la posición 2)

matriz = np.array([[1, 5], [8, 3]])
print(np.argmax(matriz, axis=0)) # Salida: [1, 0] (máximo por columnas: 8 en fila1, 5 en fila0)
print(np.argmax(matriz, axis=1)) # Salida: [1, 0] (máximo por filas)
```

Aplicación en los ejercicios:

· Ej. 1: Localizar el día más caluroso.
· Ej. 2 y 4: Identificar al mejor vendedor y el producto con mayor existencia.

---

2. numpy.argmin()

¿Qué hace?
Devuelve los índices del valor mínimo a lo largo de un eje. Análogo a argmax pero para el mínimo.

Sintaxis:

```python
numpy.argmin(a, axis=None, out=None)
```

Ejemplo:

```python
arr = np.array([5, 2, 8, 1, 3])
print(np.argmin(arr)) # Salida: 3 (valor 1)

matriz = np.array([[4, 9], [2, 6]])
print(np.argmin(matriz, axis=1)) # Salida: [0, 0] (mínimos por fila: 4 y 2)
```

Aplicación en los ejercicios:

· Ej. 1: Día más frío.
· Ej. 4: Sucursal con menor inventario.

---

3. numpy.std()

¿Qué hace?
Calcula la desviación estándar, que mide la dispersión de los datos con respecto a la media. Por defecto usa la fórmula con ddof=0 (desviación poblacional).

Sintaxis:

```python
numpy.std(a, axis=None, dtype=None, ddof=0)
```

· ddof: "Delta Degrees of Freedom". Para muestra usar ddof=1.

Ejemplo:

```python
datos = np.array([10, 12, 23, 23, 16, 23, 21, 16])
print(np.std(datos)) # Poblacional
print(np.std(datos, ddof=1)) # Muestral
```

Aplicación en los ejercicios:

· Ej. 1, 7 y 10: Medir la variabilidad de temperaturas, sensores y reporte estadístico.

---

4. numpy.var()

¿Qué hace?
Calcula la varianza, que es el cuadrado de la desviación estándar. Mide la misma dispersión pero en unidades al cuadrado.

Sintaxis:

```python
numpy.var(a, axis=None, dtype=None, ddof=0)
```

Ejemplo:

```python
arr = np.array([1, 2, 3, 4, 5])
print(np.var(arr)) # Salida: 2.0
```

Aplicación en los ejercicios:

· Ej. 1 y 10: Reporte de varianza para análisis de consistencia de datos.

---

5. numpy.where()

¿Qué hace?
Retorna los índices donde se cumple una condición booleana. También puede usarse como un "if" vectorizado: np.where(condición, valor_si_true, valor_si_false).

Sintaxis:

```python
numpy.where(condition, [x, y])
```

· Si solo se pasa la condición, devuelve las coordenadas donde es True.

Ejemplo:

```python
arr = np.array([1, 5, 8, 2, 9])
indices = np.where(arr > 5)
print(indices) # Salida: (array([2, 4]),)

# Uso ternario vectorizado
resultado = np.where(arr > 5, 100, 0)
print(resultado) # Salida: [0, 0, 100, 0, 100]
```

Aplicación en los ejercicios:

· Ej. 4: Encontrar productos agotados.
· Ej. 7: Detectar sensores fuera de rango.
· Ej. 9: Días en que el precio superó el promedio.

---

6. numpy.unique()

¿Qué hace?
Encuentra los elementos únicos de un arreglo. Puede devolver los valores, sus índices, sus conteos y otras opciones útiles.

Sintaxis:

```python
numpy.unique(ar, return_index=False, return_inverse=False, return_counts=False, axis=None)
```

Ejemplo:

```python
arr = np.array([2, 1, 2, 3, 1, 2])
unicos, conteos = np.unique(arr, return_counts=True)
print(unicos) # [1, 2, 3]
print(conteos) # [2, 3, 1]

# Encontrar la moda (valor más frecuente)
moda = unicos[np.argmax(conteos)]
print(moda) # 2
```

Aplicación en los ejercicios:

· Ej. 4: Obtener lista de productos agotados sin repetir.
· Ej. 8: Calcular la moda de las edades.

---

7. numpy.clip()

¿Qué hace?
Recorta (limita) los valores de un arreglo a un intervalo [a_min, a_max]. Los valores menores que a_min se convierten en a_min, y los mayores que a_max en a_max.

Sintaxis:

```python
numpy.clip(a, a_min, a_max, out=None)
```

Ejemplo:

```python
arr = np.array([-5, 0, 10, 15, 30])
recortado = np.clip(arr, 0, 20)
print(recortado) # [0, 0, 10, 15, 20]
```

Aplicación en los ejercicios:

· Ej. 6: Mantener los valores de brillo de la imagen dentro del rango 0–255 al incrementar o disminuir el brillo.

---

8. numpy.transpose() (o .T)

¿Qué hace?
Permuta las dimensiones de un arreglo. Para matrices 2D, es equivalente a intercambiar filas por columnas.

Sintaxis:

```python
numpy.transpose(a, axes=None)
```

O usando el atributo: a.T

Ejemplo:

```python
matriz = np.array([[1, 2, 3], [4, 5, 6]])
print(matriz.T)
# Salida:
# [[1, 4],
# [2, 5],
# [3, 6]]

# Para más de 2 dimensiones, se especifica el orden de ejes.
```

Aplicación en los ejercicios:

· Ej. 6: Obtener la imagen transpuesta como parte del procesamiento.

---

9. numpy.reshape()

¿Qué hace?
Cambia la forma (dimensiones) de un arreglo sin modificar sus datos. El número total de elementos debe coincidir.

Sintaxis:

```python
numpy.reshape(a, newshape, order='C')
```

· newshape: Tupla con las nuevas dimensiones. Se puede usar -1 para que NumPy calcule automáticamente una dimensión.

Ejemplo:

```python
arr = np.arange(12)
print(arr.reshape(3, 4))
# [[ 0, 1, 2, 3],
# [ 4, 5, 6, 7],
# [ 8, 9, 10, 11]]

# Con -1
print(arr.reshape(2, -1)) # 2 filas, 6 columnas automáticamente
```

Aplicación en los ejercicios:

· Ej. 5: Reorganizar los 30 días en 4 semanas de 7 días para calcular la producción semanal.

---

10. numpy.random.uniform()

¿Qué hace?
Genera números aleatorios con una distribución uniforme continua en el intervalo [low, high) (o [low, high] dependiendo de la precisión).

Sintaxis:

```python
numpy.random.uniform(low=0.0, high=1.0, size=None)
```

Ejemplo:

```python
# Generar 5 números entre 10 y 20
muestra = np.random.uniform(10, 20, 5)
print(muestra)

# Generar una matriz 3x3 con valores entre 0 y 1
matriz_uniforme = np.random.uniform(0, 1, (3, 3))
```

Aplicación en los ejercicios:

· Ej. 7: Simular mediciones de sensores (0–100).
· Ej. 9: Simular precios de acciones (50–200).

---

11. numpy.hstack()

¿Qué hace?
Apila arreglos en sentido horizontal (columna a columna). Es equivalente a concatenar a lo largo del eje 1 (columnas) para arreglos 2D.

Sintaxis:

```python
numpy.hstack(tup)
```

· tup: Tupla de arreglos a apilar. Deben tener la misma cantidad de filas.

Ejemplo:

```python
a = np.array([1, 2, 3])
b = np.array([4, 5, 6])
print(np.hstack((a, b))) # [1, 2, 3, 4, 5, 6]

mat1 = np.array([[1, 2], [3, 4]])
mat2 = np.array([[5, 6], [7, 8]])
print(np.hstack((mat1, mat2)))
# [[1, 2, 5, 6],
# [3, 4, 7, 8]]
```

Aplicación general:

· Se usa para combinar columnas de diferentes fuentes de datos, por ejemplo, agregar una nueva variable al conjunto de datos existente.

---

12. numpy.vstack()

¿Qué hace?
Apila arreglos en sentido vertical (fila a fila). Equivale a concatenar a lo largo del eje 0 (filas).

Sintaxis:

```python
numpy.vstack(tup)
```

Ejemplo:

```python
a = np.array([1, 2, 3])
b = np.array([4, 5, 6])
print(np.vstack((a, b)))
# [[1, 2, 3],
# [4, 5, 6]]

mat1 = np.array([[1, 2], [3, 4]])
mat2 = np.array([[5, 6], [7, 8]])
print(np.vstack((mat1, mat2)))
# [[1, 2],
# [3, 4],
# [5, 6],
# [7, 8]]
```
