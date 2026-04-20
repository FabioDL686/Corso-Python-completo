# pylint: disable=line-too-long, invalid-name, trailing-whitespace

"""Questo foglio spiega come pulire dati dei dataframe in pandas."""

import pandas as pd

df = pd.read_csv("corsopandas/calorie.csv")
print(df)

# creo un nuovo dataframe, eliminando le celle vuote con dropna()
new_df = df.dropna()
print(new_df)

# se volessimo fare questo passaggio ma senza creare un nuovo dataframe:
df.dropna(inplace=True)
print(df)

# se volessimo riempire le celle vupte invece che eliminarle, e senza creare un nuovo dataframe
df.fillna(99999, inplace=True)
print(df)

# lo possiamo fare anche su una specifica colonna:
df["Calories"].fillna(99999, inplace=True)
df["Date"].fillna("2020/12/22", inplace=True)
print(df)

# riempe gli spazi vuoti della colonna "Calories" con il valore ottenuto dalla media di tutti i valori della colonna "Calories"
df["Calories"].fillna(df["Calories"].mean(), inplace=True)
print(df)

# RISOLVERE FORMATO ERRATO
# prende la colonna date, la trasforma con datetime, e la riassocia a date
df["Date"] = pd.to_datetime(df["Date"])
print(df)

# PULIRE DATI ERRATI
# a mano, se ad esempio è un singolo dato
df.loc[7, "Duration"] = 45
print(df)

# se sono molti dati, usiamo un ciclo for
# ci manda a schermo tutti gli indici del dataframe
for index in df.index:
    print(index)

for index in df.index:
    if df.loc[index, "Duration"] > 60:
        df.loc[index, "Duration"] = 60

print(df)

# RIMUOVERE DUPLICATI
print(df.duplicated()) # ci manda a schermo eventuali dati duplicati

df.drop_duplicates(inplace=True) # inplace = True sempre perchè non vogliamo creare un nuovo dataframe
print(df)
