# pylint: disable=line-too-long, invalid-name, trailing-whitespace

"""Questo foglio spiega i tipi di dati in numpy."""

import numpy as np

# Tipi di dati in Python
# Per impostazione predefinita, Python ha questi tipi di dati:

# strings- utilizzato per rappresentare dati di testo, il testo è riportato tra virgolette. ad esempio "ABCD"
# integer- utilizzato per rappresentare numeri interi. ad esempio -1, -2, -3
# float- utilizzato per rappresentare numeri reali. ad esempio 1,2, 42,42
# boolean- utilizzato per rappresentare Vero o Falso.
# complex- utilizzato per rappresentare numeri complessi. ad esempio 1,0 + 2,0j, 1,5 + 2,5j

# Tipi di dati in NumPy
# NumPy ha alcuni tipi di dati aggiuntivi e fa riferimento a tipi di dati con un carattere, come i per gli interi, u per gli interi senza segno, ecc.

# Di seguito è riportato un elenco di tutti i tipi di dati in NumPy e dei caratteri utilizzati per rappresentarli.

# i- intero
# b- booleano
# u- intero senza segno
# f- float
# c- float complesso
# m- timedelta
# M- data e ora
# O- oggetto
# S- stringa
# U- stringa unicode
# V- blocco di memoria corretto per altro tipo (void)

# come controllare il tipo di dato
arr = np.array([1,2,3,4,5])
print(arr.dtype) # int64

arr = np.array(["a","c","b","d","d"])
print(arr.dtype) # <U1

arr = np.array([1.2,3.4,4.55])
print(arr.dtype) # float64

arr = np.array([True, False, True])
print(arr.dtype) # bool

# come creare un array di un determinato tipo:
arr = np.array([1,2,3,4,5], dtype='S') # S = stringa
print(arr) # [b'1' b'2' b'3' b'4' b'5']
# print(arr+3) # ovviamente questa operazione non funzionerà perchè diventano delle stringhe
print(arr.dtype) # |S1

arr = np.array(["1","2","3"], dtype='i') # i = intero
print(arr) # [1 2 3]
print(arr+3) # [4 5 6] questo quindi funzionerà
print(arr.dtype) # int32

# arr = np.array(["a","2","3"], dtype='i') # i = intero
# print(arr) # questo non funzionerà perchè non si possono convertire stringhe in interi

# come convertire un array già esistente
# array già esistente:
arrayesistente = np.array(["1", "2", "3"])
# creo il nuovo array prendendo quello vecchio e cambiando il tipo:
arrInt = arrayesistente.astype('i')
# oppure lo possiamo anche scrivere così:
arrInt = arrayesistente.astype(int)
print(arrInt+4) # [5 6 7]
