# pylint: disable=line-too-long, invalid-name, trailing-whitespace

"""Questo foglio spiega come creare grafici a barre con matplotlib."""

import numpy as np
from matplotlib import pyplot as plt

plt.style.use("ggplot")

indexes = np.arange(6)
# print(indexes) # [0 1 2 3 4 5]
width = 0.3

x = [25,26,27,28,29,30]
y1 = [100,120,140,110,150,145]
y2 = [90,80,120,150,170,140]

# invece di plot usiamo bar, ma matplotlib le mette sovrapposte
plt.bar(indexes,y1, label="Italiani", width=width, color="red")
plt.bar(indexes+width,y2, label="Francesi", width=width, color="#212121")
# l'escamotage per risolvere questo problema è importare nunmpy
# creiamo una lista di indici e sostituiamo la x con gli indici

# dato che noi però vogliamo usare i nostri dati (e non gli indici), introduciamo la variabile width (cioè la larghezza delle barre), e la aggiungiamo alle caratteristiche delle barre per avere più spazio sul grafico tra le barre, in modo da spostare le y2 che si sovrappongono alle y1 (questo si risolve così: indexes+width)
# ora spostiamo al centro e rinominiamo i ticks, cioè i numeri corrispondenti alle barre dell'asse x (con plt.xticks())

plt.title("Nome del grafico")
plt.xlabel("Età") 
plt.ylabel("Asse Y")
plt.legend() 
plt.xticks(indexes+width/2, x) # li mette sulla larghezza + indici /2, mentre con ,x vengono rinominati con i dati della nostra x (cioè x = [25,26,27,28,29,30])

plt.show()

# PER CREARE UN GRAFICO A BARRE ORIZZONTALE BASTA USARE plt.barh()
