# pylint: disable=line-too-long, invalid-name, trailing-whitespace

"""Questo foglio spiega come indicizzare array in numpy."""

import numpy as np

# indicizzazione = come prendere un elemento dall'array
# per gli array di 1D funziona uguale alle liste di python
lista = [1,2,3,4]
print(lista[3])

arr1d = np.array([1,2,3,4,5])
print(arr1d[3])

# array 2D
arr2d = np.array([[1,2,3],[4,5,6]])
print(arr2d[0,2]) # prende il 3, qundi array di indice 0, e dentro quell'array prende l'elemento di indice 2
print(arr2d[1,2]) # prende il 6, qundi array di indice 1, e dentro quell'array prende l'elemento di indice 2

# array 3D
arr3d = np.array([[[1,2,3],[4,5,6]],[[7,8,9],[10,11,12]]])
print(arr3d[1,1,0]) # prende il 10, per lo stesso ragionamento di quelli 2d
print(arr3d[1,0,2]) # 9
print(arr3d[0,0,1]) # 2

# indicizzazione negativa (cioè la possibilità di prendere gli elementi partendo dalla fine) con -1 che equivale allo 0 dell'indicizzazione positiva
print(arr1d[-1]) #5
print(arr2d[-1,-3]) #4
print(arr3d[-1,-1,-3]) #10
