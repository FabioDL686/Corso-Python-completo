# pylint: disable=line-too-long, invalid-name, trailing-whitespace

"""Questo foglio spiega shape e reshape in numpy."""

import numpy as np

# shape = forma
arr = np.array([1,2,3])
print(arr.shape) # (3,) cioè, una dimensione (sottointesa) e 3 il numero di elementi 

arr2 = np.array([[1,2,3],[4,5,6]])
print(arr2.shape) # (2, 3), cioè 2 dimensioni da 3 elementi

# reshape = cambiare forma
print(arr2.reshape(-1)) #[1 2 3 4 5 6], arr2 è passato da due dimensioni a una
# la reshape è una vista

# come passare da 1d a 2d
array = np.array([1,2,3,4,5,6,7,8,9,10,11,12])
print(array.reshape(4,3)) #crea un array di 2 dimensioni (come i due numeri nelle parentesi), la prima dimensione ha 4 elementi, e questi 4 elementi sono formati a loro volta da 3 elementi 
# [[ 1  2  3]
#  [ 4  5  6]
#  [ 7  8  9]
#  [10 11 12]]

# possiamo fare sempre il reshape? No, il reshape va a buon fine solo quando il numero di elementi (nel nostro caso 12 perchè array = np.array([1,2,3,4,5,6,7,8,9,10,11,12])) è uguale al risultato della moltiplicazione dei numeri nella parentesi del reshape (nel nostro caso print(array.reshape(4,3)) va a buon fine perchè 4*3=12)

# come passare da 1d a 3d (stesso ragionamento di prima)
array2 = np.array([1,2,3,4,5,6,7,8,9,10,11,12])
print(array2.reshape((2,3,2))) # 2*3=6, 6*2=12 OK
# [[[ 1  2]
#   [ 3  4]
#   [ 5  6]]

#  [[ 7  8]
#   [ 9 10]
#   [11 12]]]

print()
# con dimensioni sconosciute
array2 = np.array([1,2,3,4,5,6,7,8,9,10,11,12])
print(array2.reshape((2,-1,2)))
# [[[ 1  2]
#   [ 3  4]
#   [ 5  6]]

#  [[ 7  8]
#   [ 9 10]
#   [11 12]]]
# quel -1 dice a numpy di trovare lui quale è il numero mancante per arriavare a 12, cioè al numero totale degli elementi, e in base a dove mettiamo il -1, numpy ci crea automaticamente il nuovo array con le giuste dimensioni
print(array2.reshape((-1,2,2)))
# [[[ 1  2]
#   [ 3  4]]

#  [[ 5  6]
#   [ 7  8]]

#  [[ 9 10]
#   [11 12]]]

print(array2.reshape((3,2,-1)))
# si può mettere solo un -1 quando si lavora con le dimensioni sconosciute
# [[[ 1  2]
#   [ 3  4]]

#  [[ 5  6]
#   [ 7  8]]

#  [[ 9 10]
#   [11 12]]]

# spianare l'array (flattening = passare da un array di 2 o più dimensioni ad un array a 1 dimensione)
arr3 = np.array([[1,2,3],[4,5,6],[7,8,9]])
print(arr3.flatten()) # [1 2 3 4 5 6 7 8 9]
# oppure
print(arr3.reshape(-1)) # [1 2 3 4 5 6 7 8 9]
