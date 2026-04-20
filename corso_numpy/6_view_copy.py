# pylint: disable=line-too-long, invalid-name, trailing-whitespace

"""Questo foglio spiega view e copy in numpy."""

import numpy as np

# In NumPy, view e copy servono per ottenere un nuovo array a partire da un array esistente,
# ma funzionano in modo diverso.
#
# COPY:
# - Crea una copia reale dei dati in memoria.
# - Il nuovo array è indipendente dall'array originale.
# - Modificare la copia NON modifica l'array originale (e viceversa).
# - Chi ha la copia ne è proprietario
#
# VIEW:
# - Non crea una nuova copia dei dati in memoria.
# - Il nuovo array è solo una "vista" sugli stessi dati.
# - Array originale e vista condividono la stessa memoria.
# - Lavorare sulla vista non ti rende proprietario di quest'ultima

# come creare una copia
arr = np.array([1,2,3])
arrCopy = arr.copy()

print(arr) # [1 2 3]
print(arrCopy) # [1 2 3]

# cosa succede se io cambio un elemento dell'array originale:
arr[0] = 10
print(arr) # [10  2  3], l'originale cambia
print(arrCopy) # [1 2 3], la copia rimane uguale a come è stata creata la prima volta

# come creare una view
array = np.array([1,2,3])
arrView = array.view()

print(array) # [1 2 3]
print(arrView) # [1 2 3]

# ma se io vado a modificare l'array originale:
array[0] = 11

print(array) # [11  2  3], cambia sia l'originale
print(arrView) # [11  2  3], che la view
# e questo succede anche se vado a modificare prima l'array view

# quindi array è il proprietario dei dati
# mentre arrView è semplicemente una vista

# come si controlla il proprietario dei dati:
print(array.base) # None, se esce None vuol dire che quell'array è il proprietario perchè è esso stesso la base
print(arrView.base) # [11  2  3], se esce come risultato un array vuol dire che è una vista è l'array risultato è la base dalla quale è stata appunto creata la vista
print(arrCopy.base) # None, perchè la copia fa diventare anche proprietario
