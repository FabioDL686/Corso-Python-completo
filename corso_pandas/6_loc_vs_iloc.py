# pylint: disable=line-too-long, invalid-name, trailing-whitespace
"""Questo foglio spiega la differenza tra loc e iloc in pandas."""

# LOC = localizazzione (serve per una cella o un insieme di celle, localizza anche tramite il nome specifico di quello che stiamo cercando)
# ILOC = localizzazione per indice (localizza per riga e colonna, usando ESCLUSIVAMENTE gli indici)

import pandas as pd
df = pd.read_csv("corsopandas/pokemon.csv", index_col=1)

# con index_col=1 stiamo dicendo che il nome dei pokemon diventerà la prima colonna e quindi il nuovo indice (esempio riga 0 OPPURE riga Bulbasaur)

print(df.loc["Bulbasaur"]) # con loc prendiamo per nome
# #                  1
# Type 1         Grass
# Type 2        Poison
# Total            318
# HP                45
# Attack            49
# Defense           49
# Sp. Atk           65
# Sp. Def           65
# Speed             45
# Generation         1
# Legendary      False

print()
# che è la stessa cosa di questo:
print(df.iloc[0]) # con iloc prendiamo per indice
# #                  1
# Type 1         Grass
# Type 2        Poison
# Total            318
# HP                45
# Attack            49
# Defense           49
# Sp. Atk           65
# Sp. Def           65
# Speed             45
# Generation         1
# Legendary      False

print()
# se vogliamo prendere la riga + la colonna (cioè una cella specifica):
print(df.loc["Bulbasaur", "Total"]) # stamperà quindi 318

print()
# che è la stessa cosa di questo:
print(df.iloc[0,3]) # dove quindi 0 è l'indice della PRIMA riga (quindi Bulbasaur) e 3 e l'indice della QUARTA colonna (Total)

print()
# se vogliamo prendere più righe (con i : quindi con lo slicing):
print(df.loc["Bulbasaur":"Venusaur"]) # qui Venusaur è COMPRESO

print()
# che è la stessa cosa di questo:
print(df.iloc[0:3]) # qui indice 3 NON COMPRESO

print()
# se vogliamo tutto:
print(df.loc[:])

print()
# se vogliamo più colonne:
print(df.loc[:, ["Type 1", "HP", "Total"]]) # partendo comunque dalla prima colonna (ossia Name)

print()
print(df.loc["Bulbasaur", ["Type 1", "Total", "HP"]]) # prende solo il valore delle celle specificate da noi dalla riga Bulbasaur
# Type 1    Grass
# HP           45
# Total       318

print()
# che è la stessa cosa di questo:
print(df.iloc[0, [1,3,4]])
# Type 1    Grass
# Total       318
# HP           45
