# pylint: disable=line-too-long, invalid-name, trailing-whitespace

"""Questo foglio spiega come fare lo slicing degli array in numpy."""

import numpy as np

# slicing = prendere più numeri con l'indicizzazione (uguale alle liste di python)
arr = np.array([1,2,3,4,5])
print(arr[0:2]) #indice iniziale incluso, indice finale escluso
# [1 2]

print(arr[2:]) #da indice 2 fino alla fine
# [3 4 5]

print(arr[:3]) #da inizio fino a inidce 3 (indice 3 escluso)
# [1 2 3]

print(arr[:]) #tutti
# [1 2 3 4 5]

# SLICING NEGATIVO
print(arr[2:-1]) # da elemento di indice 2 a elemento di indice -1 (cioè l'ultimo, che comunque non è incluso)
# [3 4]

print(arr[-3:-1])
# [3 4]

# per il "verso" dello slicing negativo (cioè da sinistra a destra) ovviamente l'indice di sinistra deve essere più grande di quello di destra altrimenti ci darà come risultato un array vuoto, vediamo un esempio:
print(arr[-1:-3])
# []

# STEP, ci permette di prendere elementi in un range però saltando
arr2 = np.array([0,1,2,3,4,5,6,7,8,9,10])
print(arr2[0:-1:2]) #prende da elemento con indice 0 a elemento con indice -1 (cioè tutti gli elementi, ultimo escluso) e stampa ogni 2
# [0 2 4 6 8]

# o più semplicemente se vogliamo tutti gli elementi si può scrivere così:
print(arr2[::2])
# [ 0  2  4  6  8 10]

# SLICING ARRAY 2D E 3D
# array 2D
arr2d = np.array([[1,2,3],[4,5,6]])
print(arr2d[1,1]) #5
print(arr2d[1,1:]) # prende dall'array di indice 1, gli elementi che vanno da indice uno in poi
# [5 6]

# array 3D
arr3d = np.array([[[1,2,3],[4,5,6]],[[7,8,9],[10,11,12]]])
print(arr3d[1,0,:]) # [7 8 9]

# possiamo implementare gli step
# da ricordare, il numero degli elementi negli array deve essere uguale per tutti
arr3dstep = np.array([[[0,1,2,3,4],[4,5,6,7,8]],[[7,8,9,10,11],[10,11,12,13,14]]])
print(arr3dstep[0,0,::2]) # prendi dall'array di indice di 0, l'array di indice 0, e prende tutti gli elementi (con :) a step di 2 con (:2)
# [0 2 4]
