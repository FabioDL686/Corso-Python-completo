# pylint: disable=line-too-long, invalid-name, trailing-whitespace

"""Questo foglio spiega come creare array in numpy."""

import numpy as np

# come creare array di diverse dimensioni (0D, 1D, 2D, 3D)
# array di 0D, cioè che contiene un solo valore
arr0d = np.array(42)
print(arr0d)

# array di 1D, gli array normali
arr1d = np.array([1,2,3,4,5])
print(arr1d)

# array di 2D, un array che contiene array
arr2d = np.array([ [1,2,3,4,5],
                   [1,2,3,4,5] ])
print(arr2d)

# array di 3D, array che contiene array che contiene array
arr3d = np.array([
                  [[1,2,3],[4,5,6]],
                  [[7,8,9],[10,11,12]]
                ])
print(arr3d)

print(arr0d.ndim) #.ndim manda a schermo il numero di dimensione dell'array psecificato
print(arr1d.ndim)
print(arr2d.ndim)
print(arr3d.ndim)

# se vogliamo generare un array di dimensione scelta da noi:
arr5d = np.array([1,2,3], ndmin=5)
print(arr5d.ndim)
print(arr5d)

# se vogliamo creare velocemente array di range che vogliamo noi, o di soli 0 o di soli 1
# ARANGE
# np.arange(5,50,5), dico che voglio creare un array che va da 5 a 50 (escluso) con un salto ogni 5
arrArange = np.arange(5,50,5)
print(arrArange) # [ 5 10 15 20 25 30 35 40 45]

# volendo possiamo togliere anche il terzo numero nella parentesi di np.arange(5,50) e ci genera un array senza salti da 5 a 50 (50 escluso)
arrNoArange = np.arange(0,20)
print(arrNoArange) #[ 0  1  2  3  4  5  6  7  8  9 10 11 12 13 14 15 16 17 18 19]

# ZEROS, genera un array di soli 0, quanti gliene diamo in input
arrZeros = np.zeros(5)
print(arrZeros) #[0. 0. 0. 0. 0.]
# si possono creare anche di più dimensioni:
arrZeros = np.zeros((3,2,5)) # crea un array di 3 array, che contengono a loro volta 2 array, e che contengono a loro volta 5 elementi
print(arrZeros)
# [[[0. 0. 0. 0. 0.]
#   [0. 0. 0. 0. 0.]]

#  [[0. 0. 0. 0. 0.]
#   [0. 0. 0. 0. 0.]]

#  [[0. 0. 0. 0. 0.]
#   [0. 0. 0. 0. 0.]]]

# ONES, genera un array di soli 1, quanti gliene diamo in input 
arrOnes = np.ones(5)
print(arrOnes) #[1. 1. 1. 1. 1.]
# si possono creare anche di più dimensioni:
arrOnes = np.ones((3,2,5)) # crea un array di 3 array, che contengono a loro volta 2 array, e che contengono a loro volta 5 elementi
print(arrOnes)
# [[[1. 1. 1. 1. 1.]
#   [1. 1. 1. 1. 1.]]

#  [[1. 1. 1. 1. 1.]
#   [1. 1. 1. 1. 1.]]

#  [[1. 1. 1. 1. 1.]
#   [1. 1. 1. 1. 1.]]]
