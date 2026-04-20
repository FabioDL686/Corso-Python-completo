# pylint: disable=line-too-long, invalid-name, trailing-whitespace
"""Questo foglio spiega i dataframe in pandas."""

import pandas as pd
ds = {
    "Mesi":["Gennaio", "Febbraio", "Marzo"],
    "Giorni":[31,28,31],
    "Stagioni":["Inverno", "Inverno", "Primavera"],
    "Festivita":["Capodanno", "Carnevale", "Festa delle donne"]
}

df = pd.DataFrame(ds, index=["Riga1", "Riga2", "Riga3"])
print(df) # questa è la visualizzazione con pandas di un dataframe, comoda e intuitiva
#        Mesi  Giorni   Stagioni          Festivita
# 0   Gennaio      31    Inverno          Capodanno
# 1  Febbraio      28    Inverno          Carnevale
# 2     Marzo      31  Primavera  Festa delle donne

print(ds) # questa è la visualizzazione di base in python, molto più difficile da leggere
# {'Mesi': ['Gennaio', 'Febbraio', 'Marzo'], 'Giorni': [31, 28, 31], 'Stagioni': ['Inverno', 'Inverno', 'Primavera'], 'Festivita': ['Capodanno', 'Carnevale', 'Festa delle donne']}

print()
# come leggere un dataframe? loc = localization, va a localizzare una RIGA specifica
# print(df.loc[0])
# Mesi           Gennaio
# Giorni              31
# Stagioni       Inverno
# Festivita    Capodanno

# possiamo anche prendere più indici insieme:
# print(df.loc[[0,1]])
#        Mesi  Giorni Stagioni  Festivita
# 0   Gennaio      31  Inverno  Capodanno
# 1  Febbraio      28  Inverno  Carnevale

# ovviamente possiamo anche aggiungere l'indice della riga con index, e quindi diventerà:
# df = pd.DataFrame(ds, index=["Riga1", "Riga2", "Riga3"])
print(df.loc["Riga2"])
