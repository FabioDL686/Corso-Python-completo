# pylint: disable=line-too-long, invalid-name, trailing-whitespace

"""Questo foglio spiega come creare grafici a torta con matplotlib."""

from matplotlib import pyplot as plt

plt.style.use("ggplot")

# non per forza il risultato delle fette deve essere uguale a 100
fette = [60,40, 50, 30, 10]
# aggiungere etichette, il numero delle etichette deve essere uguale al numero di fette
etichette = ["Si", "No", "Forse", "Non so", "Preferisco non dire"]
# cambiare colori delle fette (anche in esadecimale)
colori = ["Red", "Brown", "Orange", "Green", "Blue"]
# aggiungere i bordi con wedgeprops
# cambiare l'angolo da cui parte il grafico con startangle
# separare una o più fette con explode (usando i float)
explode = [0,0,0,0,0.5] # seguendo l'ordine delle fette
# per aggiungere le percentuali usare autopct="%1.1f%%" (usando le formatsring, da vedere sulla documentazione)
plt.pie(fette, labels=etichette, colors=colori, wedgeprops={"edgecolor":"Black"}, startangle=180, explode=explode, autopct="%1.1f%%")

plt.title("Nome del grafico")
plt.show()
