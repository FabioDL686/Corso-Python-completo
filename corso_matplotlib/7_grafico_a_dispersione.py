# pylint: disable=line-too-long, invalid-name, trailing-whitespace

"""Questo foglio spiega come creare un grafico a dispersione con matplotlib."""

from matplotlib import pyplot as plt
# grafico a dispersione = scatter plot
plt.style.use("ggplot")

x = [1,5,6,8,3,2,2,7,9,1]
y = [8,8,4,6,2,7,1,3,1,7]
colors = [2,4,6,6,1,9,4,6,2,8] # e assegniamola a c= invece di scegliere noi il colore
sizes = [200,250,120,500,430,700,567,312,691,443] # e assegniamola a s= invece di scegliere noi la grandezza

plt.scatter(x,y, s=sizes, c=colors, cmap="Greens", marker="X", edgecolor="Purple", linewidth=2, alpha=0.5)
# s=200 (s = size), grandezza dei punti
# c="Green" (c = color), colore dei punti
# marker="X", sostituisce i pallini con delle X
# edgecolor="Purple", colora il bordo dei marker
# linewidth=2, dimensione del contorno
# alpha=0.5, opacità del colore di bordo e dei marker
# cmap="Greens" (cmap = color map), per l'intensità dei colori

# cambiare la GRANDEZZA e l'INTENSITA DEL COLORE del punto, creiamo una lista di colori e la assegniamo a c=
# creiamo la legenda delle intensità dei colori
colorbar = plt.colorbar()
colorbar.set_label("Intensità")

plt.title("Nome del grafico")
plt.show()
