# pylint: disable=line-too-long, invalid-name, trailing-whitespace

"""Questo foglio spiega come installare numpy."""

# documentazione ufficiale: https://numpy.org/doc/stable/user/index.html 
# documentazione w3school (più semplice): https://www.w3schools.com/python/numpy/default.asp

# numpy è una libreria di python creata per lavorare con gli array, simili alle liste di python, ma sono 50 volte più veloci (utili per la data science che è una branca dell'informatica in cui si studia come archiviare, utilizzare e analizzare i dati per ricavarne informazioni). Con gli array di numpy possimao fare tante operazioni algebriche e matematiche

# INSTALLAZIONE
# pip install numpy
# python -m pip install numpy

import numpy as np

# creiamo un array
arr = np.array([1,2,3,4,5])
# che sarebbe uguale a questo
lista = [1,2,3,4,5]
print(arr)
print(lista)

# la differenza sostanziale sta nelle operazioni matematiche che si possono fare con gli array
print(arr*5) # *5 nell'array moltiplica ogni numero dell'array per 5: [ 5 10 15 20 25]
print(lista*5) # *5 nella lista invece, duplica semplicemente la lista cinque volte: [1, 2, 3, 4, 5, 1, 2, 3, 4, 5, 1, 2, 3, 4, 5, 1, 2, 3, 4, 5, 1, 2, 3, 4, 5]

print(arr+5) # [ 6  7  8  9 10]
print(lista+5) # TypeError: can only concatenate list (not "int") to list
