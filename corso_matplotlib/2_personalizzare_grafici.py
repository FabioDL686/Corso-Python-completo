# pylint: disable=line-too-long, invalid-name, trailing-whitespace

"""Questo foglio spiega come personalizzare grafici con matplotlib."""

from matplotlib import pyplot as plt
# per tutto quello che vediamo in questi esempi, si rimanda alla documentazione per vedere tutte le funzioni al completo

# se volessimo utilizzare uno degli stili predefiniti, usiamo questa funzione all'inizio del foglio, mettendo tra le virgolette il nome di uno degli stili predefiniti
# plt.style.use("dark_background")

# ricreiamo un grafico come nella lezione precedente
x = [25,26,27,28,29,30]
y = [100,120,140,110,150,145]
# aggiungiamo una seconda linea
y2 = [90,80,120,150,170,140]

plt.plot(x,y, label="Italiani", color="red", linewidth=5, linestyle="--")
# aggiungiamo la seconda line nel grafico
plt.plot(x,y2, label="Francesi", color="#212121", linestyle="dotted", marker="o")

# COLORE, DIMENSIONE, STILE LINEA, MARCATORI
# per l'aggiunta dei colori possiamo sia usare i numeri esadecimali con cancelletto (#RGBA), che il nome completo del colore
# linewidth=5, aumenta la grandezza della linea
# per lo stile della linea, linestyle="--" per linee trattegiate, linestyle="dotted" per linee a puntini
# per i marvatori, marker="o" aggiunge dei pallini in ogni punto da marcare del grafico

plt.title("Nome del grafico") #aggiunge un titolo al grafico
plt.xlabel("Età") #aggiunge un titolo all'asse x
plt.ylabel("Asse Y") #aggiunge un titolo all'asse y
# plt.legend(["Italiani", "Francesi"]) #aggiunge una legenda, dove il primo elemento si riferisce a y, il secondo a y2 e così via
# per facilitare però questo passaggio nel caso in cui i nostri dati siano molti ci basta fare semplicemente:
plt.legend() # e aggiungere il valore label alla riga che ci interessa, in modo da facilitare la lettura dei dati
plt.grid() # aggiunge una griglia

plt.show()

# stili predefiniti
print(plt.style.available)
# ['Solarize_Light2', '_classic_test_patch', '_mpl-gallery', '_mpl-gallery-nogrid', 'bmh', 'classic', 'dark_background', 'fast', 'fivethirtyeight', 'ggplot', 'grayscale', 'petroff10', 'seaborn-v0_8', 'seaborn-v0_8-bright', 'seaborn-v0_8-colorblind', 'seaborn-v0_8-dark', 'seaborn-v0_8-dark-palette', 'seaborn-v0_8-darkgrid', 'seaborn-v0_8-deep', 'seaborn-v0_8-muted', 'seaborn-v0_8-notebook', 'seaborn-v0_8-paper', 'seaborn-v0_8-pastel', 'seaborn-v0_8-poster', 'seaborn-v0_8-talk', 'seaborn-v0_8-ticks', 'seaborn-v0_8-white', 'seaborn-v0_8-whitegrid', 'tableau-colorblind10']
