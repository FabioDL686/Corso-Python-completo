# pylint: disable=line-too-long, invalid-name, trailing-whitespace

"""Questo foglio spiega la classe random in numpy."""

import numpy as np
from numpy import random 
# per approfondimenti: https://www.w3schools.com/python/numpy/numpy_random.asp
# prima importiamo random da numpy

numero = random.randint(100) # genera un numero casuale da 0 a 100
print(numero)

numero0o1 = random.rand() # genera un numero casuale da 0 a 1
print(numero0o1)

# creiamo un array di 1D, con 5 elementi compresi tra 0 e 100
arr = random.randint(100, size=5)
print(arr)

# creiamo un array di 2D, con 5 elementi per array compresi tra 0 e 100
arr = random.randint(100, size=(3,5))
print(arr)

# creiamo un array di 3D, con 2 elementi per array compresi tra 0 e 100
arr = random.randint(100, size=(3,5,2))
print(arr)

# possiamo fare lo stesso discorso con rand, ovviamente specificando solo la size perchè l'intervallo dei numeri è sempre da 0 a 1 e quindi non c'è bisogno che lo specifichiamo noi
arr = random.rand(2) 
print(arr)

arr = random.rand(2,3) 
print(arr)

arr = random.rand(2,3,2) 
print(arr)

# CHOICE, per estrarre valore e generare array
arr2 = np.array([1,2,3,4,5,6])
print(random.choice(arr2)) # ci stamperà un numero casuale tra quelli presenti in arr2

# come generare array con valori casuali scelti da un array scritto da noi:
arrChoice = random.choice(arr2, size=5)
print(arrChoice) 

arrChoice = random.choice(arr2, size=(5,2))
print(arrChoice)

arrChoice = random.choice(arr2, size=(5,2,2))
print(arrChoice)

# DATA DISTRIBUTION (con probabilità)
values = np.array([10,20,30,40,50]) # questi sono i numeri che potranno uscire
probability = np.array([0.1, 0.2, 0.5, 0.2, 0.0]) # e sotto di loro la percentuale di probabilità nella quale un determinato può uscire, ovviamente la somma di questi numeri non può superare l'1 (cioè il 100%) perchè darebbe errore

arrProb = random.choice(values, p=probability, size=10)
print(arrProb) # [20 30 30 30 10 30 40 20 10 30]

# potevamo anche scriverlo così
values = np.array([10,20,30,40,50])
arrProb = random.choice(values, p=([0.0, 0.0, 0.5, 0.0, 0.5]), size=10)
print(arrProb)

# aggiungendo numeri alla size possiamo crearlo di più dimensioni
values = np.array([10,20])
arrProb = random.choice(values, p=([0.0, 1]), size=(2,3))
print(arrProb)

values = np.array([10,20])
arrProb = random.choice(values, p=([0.5, 0.5]), size=(2,3,2))
print(arrProb)

# SHUFFLE (agisce su array) e PERMUTATION (crea nuovo array)
# shuffle = mischiare
# shuffle agisce e mischia lo stesso array
arr3 = np.array([1,2,3,4,5,6])
random.shuffle(arr3)
print(arr3) # [1 6 2 4 3 5]

# permutation funziona solo se creiamo un nuovo array
arr4 = random.permutation(arr3)
print(arr4) # [1 4 3 5 6 2]
