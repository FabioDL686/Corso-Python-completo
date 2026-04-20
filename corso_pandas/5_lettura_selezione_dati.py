# pylint: disable=line-too-long, invalid-name, trailing-whitespace
"""Questo foglio spiega come leggere e selezionare dati dai dataframe in pandas."""

import pandas as pd

# prendere righe con lo slicing (ovvero gli intervalli), head (testa), tail (coda)
df = pd.read_csv("corsopandas/pokemon.csv")
# print(df[0]) # ci darà errore
print(df[0:100]) # da 0 a 100 (100 non compresa) ecc

print(df.head(1)) # la prima riga in assoluto (partendo da SOPRA)
print(df.tail(1)) # la prima riga in assoluto (partendo da SOTTO)

print()
# come prendere una sola colonna, più colonne, colonne con slicing
# come prendere una sola colonna:
print(df["Name"]) # prende solo la colonna name
print(df["Name"][0:4]) # prende solo la colonna name, da riga 0 a riga 4 (4 non compreso)
print(df["Name"].head(3)) # possiamo combinare i metodi

print()
# come prendere più colonne:
print(df[["Name", "HP", "Generation"]])
print(df[["Name", "HP", "Generation"]][10:15])
print(df[["Name", "HP", "Generation"]].head(3))
