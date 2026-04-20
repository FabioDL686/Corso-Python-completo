# pylint: disable=line-too-long, invalid-name, trailing-whitespace

"""Questo foglio spiega le funzioni universali in numpy."""

import numpy as np
# le funzioni universali (o UFUNC) sono delle funzioni che ci permettono di effettuare delle operazioni matematiche sugli array

print(type(np.add)) # <class 'numpy.ufunc'>

# creiamo una nostra UFUNC
arr = np.array([1,2,3,4,5])
def addCinque(x):
    return x + 5

# ora registriamo la nostra funziona, così questa funzione può funzionare anche eventualmente con una normale lista di python, perchè verrebbe trasformata in automatico da numpy in un array
addCinque = np.frompyfunc(addCinque, 1,1) # il primo 1 indica quanti elementi abbiamo in input (solo uno cioè la x), e il secondo 1 si riferisce all'output (solo 1 perchè otteniamo l'array in entrata, e l'array+5 in uscita) 

print(addCinque(arr)) # [6 7 8 9 10]

# UFUNC di numpy (ricordando che usando np le liste di python avrebbero lo stesso funzionamento degli array di numpy)
arr1 = np.array([10,20,30,40,50])
arr2 = np.array([5,10,15,20,25])

# addizione
arr3 = np.add(arr1, arr2)
print(arr3) # [15 30 45 60 75]

# sottrazione
arr3 = np.subtract(arr1, arr2)
print(arr3) # [ 5 10 15 20 25]

# moltiplicazione
arr3 = np.multiply(arr1, arr2)
print(arr3) # [  50  200  450  800 1250]

# divisione
arr3 = np.divide(arr1, arr2)
print(arr3) # [2. 2. 2. 2. 2.]

# potenza
arr3 = np.power(arr1, arr2)
print(arr3) # [100000 10240000000000 -2659889346031157248 1152921504606846976 187601812243611648]

# resto della divisione con mod
arr3 = np.mod(arr1, arr2)
print(arr3) # [0 0 0 0 0]

# resto della divisione con remainder
arr3 = np.remainder(arr1, arr2)
print(arr3) # [0 0 0 0 0]

# arrotondare dei float con trunc, ceil, floor
arr4 = np.trunc([4.6782, 2.3556])
print(arr4) # [4. 2.]

arr5 = np.ceil([4.6782, 2.3556])
print(arr5) # [5. 3.]

arr6 = np.floor([4.6782, 2.3556])
print(arr6) # [4. 2.]
