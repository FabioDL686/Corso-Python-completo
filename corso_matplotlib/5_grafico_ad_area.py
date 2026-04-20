# pylint: disable=line-too-long, invalid-name, trailing-whitespace

"""Questo foglio spiega come creare grafici ad area con matplotlib."""

import numpy as np
from matplotlib import pyplot as plt

plt.style.use("ggplot")

# creo le assi x e y come array di numpy perchè con le semplici liste di python non potremmo usare le condizioni (e quindi fare operazioni)
x = np.array([25,26,27,28,29,30])
y = np.array([80,150,170,130,140,190])
media = 140 # valore d'esempio

plt.plot(x,y)
# per colorare l'area del grafico che ci interessa
plt.fill_between(x,y,media,where=(y > 150), color="Red", alpha=0.2,interpolate=True)
# dico di colore tra x e y, con color scelgo il colore e con aplha l'opacità del colore, mentre interpolate=True rende il riempimento continuo e matematicamente corretto, evita tagli netti quando la condizione cambia (si usa quando c'è una condizione)
# dico di colore tra x,y, e la media,con la condizione che y>150

plt.title("Nome del grafico")
plt.show()
