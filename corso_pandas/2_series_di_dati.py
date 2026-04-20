# pylint: disable=line-too-long, invalid-name, trailing-whitespace
"""Questo foglio spiega le series di dati in pandas."""

# una serie è letteralmente una colonna della nostra tabella (cioè del nostro dataframe) o anche un array di una dimensione (cioè un array con dentro una sola serie di elementi).
# Il DataFrame è l'insieme delle colonne, cioè una tabella, dove l'indice crea la riga e la serie crea la colonna

# creiamo una serie
import pandas as pd

serie = [5, 10, 15, 20, 25]
print(serie)

print()

pandaseries = pd.Series(serie, index=["perUno", "perDue", "perTre", "perQuattro", "perCinque"])
print(pandaseries)

# il risultato dei due print sarà questo, da qui notiamo la differenza sostanziale tra i due:
# il primo sarà visualizzato come una semplice lista
# [5, 10, 15, 20, 25]

# il secondo viene capovolto in una colonna alla quale vengono associati in automatico degli id
# 0     5
# 1    10
# 2    15
# 3    20
# 4    25

print()
# come prendere i dati per index
print(pandaseries.iloc[0])

print()
# come aggiungere label (o etichette, cioè l'indice della riga) ai nostri dati e come prendere i dati per label
# vedi sopra nel dataset, index=["perUno", "perDue", "perTre", "perQuattro", "perCinque"], diamo noi un indice personalizzato, altrimenti pandas usa quello di default, e dobbiamo mettere per forza un indice per ogni elemento
print(pandaseries["perCinque"])

print()
# come creare una serie da un dict e come prendere solo alcuni item
ds = {"x": 5, "y": 10, "z": 15, "w": 20, "j": 25}

# series = pd.Series(ds)
series = pd.Series(ds, index=["x", "j"])
# questo al contarario di prima che ci dava errore se non specificavamo un indice per ogni elemento, andrà a buon fine ma creerà una tabella solo con gli indici che abbiamo specificato, quindi così composta:
# x     5
# j    25

print(series)
