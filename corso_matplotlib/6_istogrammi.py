# pylint: disable=line-too-long, invalid-name, trailing-whitespace

"""Questo foglio spiega come creare istogrammi con matplotlib."""

from matplotlib import pyplot as plt

plt.style.use("ggplot")

x = [13,18,18,22,25,27,29,29,30,35,36,37,40,41,45,45,54,56,65]

# possiamo creare noi i bins, creiamo ora dei bins che vanno per fasce d'età
bins=[10,20,30,40,50,60,70]

plt.hist(x,bins=bins, color="Grey", edgecolor="Black") 
# i bins sono i contenitori (intervalli) in cui vengono raggruppati i dati. Ogni bin rappresenta un intervallo di valori, l’altezza della barra indica quanti dati cadono in quell’intervallo. I bins sono quindi i “contenitori” che raggruppano i dati per mostrare come sono distribuiti, dividono i dati in intervalli e l’altezza di ogni barra mostra quanti valori cadono in quell’intervallo.
# bins=bins invece di bins=6
# color="Grey", edgecolor="Black", colora le barre e colora i contorni delle barre

# axvline = axis vertical line, aggiunge una linea verticale ad esempio per visualizzare l'età media, di colore rosso e larghezza 3:
plt.axvline(27, color="Red", linewidth="3")

plt.title("Nome del grafico")
plt.show()
