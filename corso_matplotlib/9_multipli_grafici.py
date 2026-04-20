# pylint: disable=line-too-long, invalid-name, trailing-whitespace

"""Questo foglio spiega come lavorare con multipli grafici con matplotlib."""

from matplotlib import pyplot as plt

plt.style.use("ggplot")

# per lavorare con più grafici introduciamo il concetto di figure
#inteso figure come finestra, e axes come grafico
fig1, (ax1,ax2) = plt.subplots(nrows=2, ncols=1, sharex=True)
# sharex=True, prende i numeri dell'asse x di entrambi i grafici e li lascia solo sull'asse x del grafico inferiore per evitare ridondanza

# come creare più finestre? Basta duplicare
fig2, (ax11,ax22) = plt.subplots(nrows=2, ncols=1, sharex=True)
# e vado a lavorare separatamente anche su ax11 e ax22 per creare altri grafici sulle altre figure

# dove ax1 e ax2 sono i due grafici, che compariranno in fig che è singola, quindi una fig, due grafici
# plt.subplots(nrows=2, ncols=1), nrows = numero righe * ncols = numero colonne, 2*1=2 quindi saranno appunto due grafici in colonna (perchè ncols = 1) uno sopra l'altro (e quindi saranno due righe perchè nrows=2)

x = [1,2,3,4,5]
y = [3,6,7,2,5]

# quindi adesso associamo al nostro subplot e trasformiamo le caratteristiche dandole al subplot:
# plt.plot(x,y)
# diventa
ax1.plot(x,y) # ax.plot(x,y)
ax2.plot(x,y)

# plt.title("Nome del grafico")
# plt.xlabel("Prova")
# diventano
ax1.set_title("Nome del subplot (grafico axis 1)") # ax.set_title("Nome del subplot")
ax2.set_xlabel("X subplot (grafico axis 2)") # ax.set_xlabel("X subplot")

# perchè facendo così solo il grafico in alto avrà il titolo del grafico, e solo il grafico in basso avrà il titolo dell'asse X, per evitare ridondanza e rendere il grafico più leggibile

# vediamo come avere più grafici in una finestra

plt.show() # questo show si riferisce in generale a matplotlib
