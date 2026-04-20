# pylint: disable=line-too-long, invalid-name, trailing-whitespace

"""Questo foglio spiega come cercare, ordinare e filtrare array in numpy."""

import numpy as np

# CERCARE
arr = np.array([1,2,3,4,5,4,4])
# vogliamo cercare i 4, cioè gli indici di ogni 4 presente nell'array
arrIndici = np.where(arr == 4)
print(arrIndici) 
# (array([3, 5, 6]),)

# possiamo anche trovare gli indici dei numeri pari
arr2 = np.array([0,1,2,3,4,5,6,7,8])
arrIndiciPari = np.where(arr2%2 == 0)
arrIndiciDispari = np.where(arr2%2 == 1)
print(arrIndiciPari) #(array([0, 2, 4, 6, 8]),)
print(arrIndiciDispari) #(array([1, 3, 5, 7]),)

# ORDINARE
# numeri
arr3 = np.array([6,8,3,4,5,9,1,2,7])
arrOrdinato = np.sort(arr3)
print(arrOrdinato) # [1 2 3 4 5 6 7 8 9]

# o stringhe
arr4 = np.array(["Edoardo", "Marco", "Anna", "Luca"])
arrOrdinato2 = np.sort(arr4)
print(arrOrdinato2) # ['Anna' 'Edoardo' 'Luca' 'Marco']

# si può fare anche con array di 2 o più dimensioni
arr5 = np.array([[6,8,3,4],[5,9,1,2]])
arrOrdinato3 = np.sort(arr5)
print(arrOrdinato3)
# [[3 4 6 8]
#  [1 2 5 9]]

# FILTRARE
# con esempio statico (cioè creato da noi)
arr6 = np.array([1,2,3,4])
filtroPari = [False, True, False, True]
arrayFiltrato = arr6[filtroPari]
print(arrayFiltrato) # [2 4], cioè solo quelli che noi abbiamo filtrato per True

# con esempio dinamico
arr7 = np.array([1,2,3,4,5,6,7,8,9,10])
filtro = []

# creo un for che appende al filtro True se i numeri sono pari e False se i numeri sono dispari
for numero in arr7:
    if numero%2 == 0:
        filtro.append(True)
    else:
        filtro.append(False)

arrayFiltrato = arr7[filtro]
print(arrayFiltrato) # [ 2  4  6  8 10]

# grazie a numpy però possiamo usare una scorciatoia per evitare questo ciclo for
arr8 = np.array([1,2,3,4,5,6,7,8,9,10])
filtro2 = arr8%2 == 0

arrayFiltrato2 = arr8[filtro2]
print(arrayFiltrato2) # stesso risultato [ 2  4  6  8 10]
