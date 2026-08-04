# EJERCICIO 6

import numpy as np

print("Procesamiento de imágenes")
imagen = np.random.randint(0, 256, size=(15, 15))
print("Imagen original (15x15) generada:")
print("Primeros 5x5 píxeles:\n", imagen[:5, :5])

# Incrementar brillo
brillo_alto = np.clip(imagen + 50, 0, 255)
# Disminuir brillo
brillo_bajo = np.clip(imagen - 50, 0, 255)
# Invertir
invertida = 255 - imagen
# Transpuesta
transpuesta = np.transpose(imagen)

print("Brillo incrementado:\n", brillo_alto[:5, :5])
print("Brillo disminuido:\n", brillo_bajo[:5, :5])
print("Invertida:\n", invertida[:5, :5])
print("Transpuesta (5x5):\n", transpuesta[:5, :5])
