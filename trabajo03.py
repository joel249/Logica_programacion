import random
import numpy as np

#Crea un array con los numeros del 0 al 20
lista=list(range(0,21))
print(lista)

# Array de 10 números aleatorios entre 0 y 1
numeros_aleatorios = [random.random() for _ in range(10)]
print("Array de 10 números aleatorios entre 0 y 1:")
print(numeros_aleatorios)

#  Matriz 3x3 con valores del 1 al 9
matriz_3x3 = [
    [1, 2, 3],
    [4, 5, 6],
    [7, 8, 9]
]
print("\nMatriz 3x3 con valores del 1 al 9:")
for fila in matriz_3x3:
    print(fila)

#02
#
#

# Array de ejemplo
array = [2, 5, 1, 8, 4]

# Convertimos a array de NumPy
np_array = np.array(array)

# Cálculos estadísticos
media = np.mean(np_array)
mediana = np.median(np_array)
desviacion = np.std(np_array)
varianza = np.var(np_array)

print("Array original:", array)
print(f"Media: {media}")
print(f"Mediana: {mediana}")
print(f"Desviación estándar: {desviacion}")
print(f"Varianza: {varianza}")

# Normalizar el array 
# Valores mínimo y máximo
min_val = np.min(np_array)
max_val = np.max(np_array)

# Normalización
array_normalizado = (np_array - min_val) / (max_val - min_val)
print("Array normalizado (0-1):", array_normalizado)

#
#03
#
# Array de 20 números aleatorios entre 0 y 1
array = [random.random() for _ in range(20)]
print("Array original:")
print(array)

# Convertimos a array de NumPy para facilitar operaciones
np_array = np.array(array)

# Quedarse solo con los valores mayores a 0.5
mayores_05 = np_array[np_array > 0.5]
print("\nValores mayores a 0.5:")
print(mayores_05)

# Reemplazar valores menores que 0.3 por 0
np_array[np_array < 0.3] = 0
print("\nArray con valores menores a 0.3 reemplazados por 0:")
print(np_array)
