# pylint: disable=line-too-long, invalid-name, trailing-whitespace

"""Questo foglio spiega come installare matplotlib."""

# pip install matplotlib (su terminale)
# python -m pip install (questo forza pip a installare i pacchetti)

from matplotlib import pyplot as plt

# creiamo un grafico, con asse x e y
x = [25,26,27,28,29,30]
y = [100,90,120,140,120,150]

# plot = grafico
plt.plot(x,y)
plt.show() # sarebbe il print (ci apre il grafico in una nuova finestra)
