# pylint: disable=line-too-long, invalid-name, trailing-whitespace
"""Questo foglio spiega come filtrare dati dei dataframe in pandas."""

import pandas as pd

df = pd.read_csv("corsopandas/pokemon.csv")

# è come dire, sto mandando a schermo quella parte di dataframe in cui il dataframe Name == "Bulbasaur"
print(df[df.Name == "Bulbasaur"])

# diverso da
print(df[df.Name != "Bulbasaur"])

# str.contains = stringa che contiene
print(df[df["Name"].str.contains("saur")])

# isin, cioè che il nome deve essere presente in filtro (filtro creato da me)
filtro = ["Bulbasaur", "Charmander", "Squirtle"]
print(df[df["Name"].isin(filtro)])

# maggiore di
print(df[df["Total"] > 700])

# minore di
print(df[df["Total"] < 200])

# ~, tilde, diciamo che vogliamo il contrario di quello che scriviamo come condizione
print(df[~df["Total"] < 200])

# condizioni multiple con AND (&) e OR (|)
# le condizioni vanno scritte entrambe tra le parentesi tonde
print(df[(df["Total"] > 700) & (df["Sp. Atk"] > 160)])

print(df[(df["Total"] > 760) | (df["Total"] < 250)])

# loc, prima mettiamo la condizione (: se vogliamo tutte le righe), e poi dopo la virgola specifichiamo quale colonne vogliamo
print(df.loc[(df.Name == "Bulbasaur")])
print(df.loc[(df.Name == "Bulbasaur"), ["Name", "HP", "Generation"]])
print(df.loc[(df["Name"].str.contains("saur")), ["Name", "HP", "Generation"]])

# query
print(df.query('Name == "Bulbasaur"'))
print(df.query('Total > 750 and Speed > 100')) # nella query and e or si scrivono così in maniera letterale
