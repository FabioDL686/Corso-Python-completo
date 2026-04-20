# pylint: disable=line-too-long, invalid-name, trailing-whitespace

"""Questo foglio spiega come iterare array in numpy."""

import numpy as np

# per array da 1D
arr = np.array([1,2,3,4,5,6])

for x in arr:
    print(x)
# 1
# 2
# 3
# 4
# 5
# 6

# per array da 2D
arr2 = np.array([[1,2,3],[4,5,6]])

for x in arr2:
    print(x)
# [1 2 3]
# [4 5 6]

for x in arr2:
    for y in x:
        print(y)
# 1
# 2
# 3
# 4
# 5
# 6

# per array da 3D
arr3 = np.array([[[1,2,3],[4,5,6]],[[7,8,9],[10,11,12]]])
for x in arr3:
    for y in x:
        print(y)
# [1 2 3]
# [4 5 6]
# [7 8 9]
# [10 11 12]

for x in arr3:
    for y in x:
        for z in y:
            print(z)
# 1
# 2
# 3
# 4
# 5
# 6
# 7
# 8
# 9
# 10
# 11
# 12

# se vogliamo iterare tutto in una volta sola senza creare un for per ogni dimensione, possiamo usare nditer:
# dove nditer = number dimension iter
for x in np.nditer(arr3):
    print(x)
# 1
# 2
# 3
# 4
# 5
# 6
# 7
# 8
# 9
# 10
# 11
# 12

# con nditer possiamo anche cambiare il tipo di dato
# con flags=['buffered'] (che bisogna sempre mettere) stiamo dicendo di attivare il buffered su questo: op_dtypes=['S'] dove op_dtypes = tipo di dato di output, e trasforma da intero a stringa 
for x in np.nditer(arr3, flags=['buffered'], op_dtypes=['S']):
    print(x)
# np.bytes_(b'1')
# np.bytes_(b'2')
# np.bytes_(b'3')
# np.bytes_(b'4')
# np.bytes_(b'5')
# np.bytes_(b'6')
# np.bytes_(b'7')
# np.bytes_(b'8')
# np.bytes_(b'9')
# np.bytes_(b'10')
# np.bytes_(b'11')
# np.bytes_(b'12')

# come iterare a step
arr4 = np.array([[1,2,3,4],[5,6,7,8]])
for x in np.nditer(arr4[:,::2]): #prende tutte le dimensioni, poi tutti gli elementi, e poi salta ogni 2
    print(x)
# 1
# 3
# 5
# 7

# come prendere indice con ndenumerate:
for index, x in np.ndenumerate(arr4):
    print(index, x)
# (0, 0) 1
# (0, 1) 2
# (0, 2) 3
# (0, 3) 4
# (1, 0) 5
# (1, 1) 6
# (1, 2) 7
# (1, 3) 8

