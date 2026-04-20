# pylint: disable=line-too-long, invalid-name, trailing-whitespace
"""Questo foglio spiega come modificare dati dei dataframe in pandas."""

import pandas as pd

df = pd.read_csv("corsopandas/pokemon.csv")

# modificare una colonna con loc: df.loc[condizione]
print(df.loc[df["Name"] == "Bulbasaur"])

# mi prendi questa riga: df.loc[df["Name"] == "Bulbasaur"
# e mi fai diventare la colonna che io ti indico: , "Name"]
# uguale a: = "Babasaur"
df.loc[df["Name"] == "Bulbasaur", "Name"] = "Babasaur"
print(df.head(1))

# modificare più colonne
df.loc[df["Name"] == "Babasaur", "Name"] = "Bulbasaur"
df.loc[df["Name"] == "Bulbasaur", ["Type 1", "Type 2"]] = "Qwerty"
print(df.head(1))

# modificare più valori
df.loc[df["Name"] == "Bulbasaur", ["Type 1", "Type 2"]] = ["Grass", "Poison"]
print(df.head(1))

# multiple condizioni
df.loc[(df["Name"].str.contains("saur")) & (df["Total"]>500), ["Type 1", "Type 2"]] = ["qwerty", "jdhdh"]
print(df.head(4))
