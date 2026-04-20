# pylint: disable=line-too-long, invalid-name, trailing-whitespace
"""Questo foglio spiega come salvare dati dei dataframe in CSV e Excel in pandas."""

import pandas as pd

df = pd.read_csv("corsopandas/pokemon.csv")

# creiamo un sotto dataframe in cui prendo solo le colonne Name, ID e Total
df2 = df[["Name", "ID", "Total"]]
print(df2)

# CSV
df2.to_csv("corsopandas/mini_pokemon.csv", index = False) # mettiamo il percorso e il nome del csv che vogliamo .csv, index=False lo crea senza indice

# CSV COMPRESSO
compressed_options = dict(method='zip', archive_name='nuovi_pokemon.csv') # specifico le opzioni di compressione, e metto come tipo di file ovviamente csv
df2.to_csv('corsopandas/nuovi_pokemon.zip', index=False, compression=compressed_options) # specifico che il file compresso csv creato sopra (che passo in questo modo: compression=compressed_options), deve essere .zip

# EXCEL
df2.to_excel('corsopandas/nuovi_pokemon.xlsx', index=False, sheet_name="Pokemon Totali")
# con sheet_name="Pokemon Totali" possiamo anche rinominare il foglio, che di base viene creato con nome "Sheet 1"

# se volessimo creare più fogli
df3 = df[["Name", "HP", "Sp. Atk"]]
df4 = df[["Name", "Attack", "Sp. Atk", "Speed", "Generation"]]

# creo un ciclo for con with, in cui uso la funzione ExcelWriter, in cui il writer è il foglio che verrà creato
with pd.ExcelWriter("corsopandas/fogli_excel_pokemon.xlsx") as writer:
    df2.to_excel(writer, sheet_name="Totali", index=False)
    df3.to_excel(writer, sheet_name="Stats", index=False)
    df4.to_excel(writer, sheet_name="Qwerty", index=False)

# come appendere ad un foglio già esistente
# creo un nuovo sotto dataframe
df5 = df.iloc[0:10, 0:4] # da riga 0 a riga 10 non compresa, da colonna 0 a colonna 4 non compresa
print(df5)

# aggiungiamo alla fine (quindi appendiamo con mode='a') del foglio già esistente nuovi_pokemon.xlsx, il nostro sotto dataframe df5, che sarà un nuovo foglio excel chiamato "foglio appeso"
with pd.ExcelWriter('corsopandas/nuovi_pokemon.xlsx', mode='a') as writer:
    df5.to_excel(writer, sheet_name="foglio appeso")
