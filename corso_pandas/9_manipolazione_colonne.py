# pylint: disable=line-too-long, invalid-name, trailing-whitespace
"""Questo foglio spiega come manipolare le colonne dei dataframe in pandas."""

import pandas as pd

df = pd.read_csv("corsopandas/pokemon.csv")
# AGGIUNGERE: una o più colonne con nome, insert (indice, nome, valore), loc[:, "Nome"] = valore

# AGGIUNGERE UNA COLONNA
df["Wii"] = "2nd"
print(df)
# cerca la colonna "Wii", visto che non la trova, la crea e ci mette il valore "2nd" in tutte le righe
#       ID                   Name   Type 1  ... Generation  Legendary  Wii
# 0      1              Bulbasaur    Grass  ...          1      False  2nd
# 1      2                Ivysaur    Grass  ...          1      False  2nd
# 2      3               Venusaur    Grass  ...          1      False  2nd
# 3      3  VenusaurMega Venusaur    Grass  ...          1      False  2nd
# 4      4             Charmander     Fire  ...          1      False  2nd
# ..   ...                    ...      ...  ...        ...        ...  ...
# 795  719                Diancie     Rock  ...          6       True  2nd
# 796  719    DiancieMega Diancie     Rock  ...          6       True  2nd
# 797  720    HoopaHoopa Confined  Psychic  ...          6       True  2nd
# 798  720     HoopaHoopa Unbound  Psychic  ...          6       True  2nd
# 799  721              Volcanion     Fire  ...          6       True  2nd

# [800 rows x 14 columns]

# AGGIUNGERE PIU COLONNE
df[["Wii", "Switch", "Gameboy"]] = ["2nd", "7th", "1st"]
print(df[["Name", "Total","Wii", "Switch", "Gameboy"]])

#                       Name  Total  Wii Switch Gameboy
# 0                Bulbasaur    318  2nd    7th     1st
# 1                  Ivysaur    405  2nd    7th     1st
# 2                 Venusaur    525  2nd    7th     1st
# 3    VenusaurMega Venusaur    625  2nd    7th     1st
# 4               Charmander    309  2nd    7th     1st
# ..                     ...    ...  ...    ...     ...
# 795                Diancie    600  2nd    7th     1st
# 796    DiancieMega Diancie    700  2nd    7th     1st
# 797    HoopaHoopa Confined    600  2nd    7th     1st
# 798     HoopaHoopa Unbound    680  2nd    7th     1st
# 799              Volcanion    600  2nd    7th     1st

# [800 rows x 5 columns]

# AGGIUNGERE CON INSERT(indice, nome, valore) questo è l'unico modo per aggiungere una colonna nella posizione scelta da noi, gli altri metodi le aggiungeranno tutte in coda
df.insert(2, "Nome", "bho")
print(df)

#       ID                   Name Nome   Type 1  Type 2  Total  HP  Attack  Defense  Sp. Atk  Sp. Def  Speed  Generation  Legendary  Wii Switch Gameboy
# 0      1              Bulbasaur  bho    Grass  Poison    318  45      49       49       65       65     45           1      False  2nd    7th     1st
# 1      2                Ivysaur  bho    Grass  Poison    405  60      62       63       80       80     60           1      False  2nd    7th     1st
# 2      3               Venusaur  bho    Grass  Poison    525  80      82       83      100      100     80           1      False  2nd    7th     1st
# 3      3  VenusaurMega Venusaur  bho    Grass  Poison    625  80     100      123      122      120     80           1      False  2nd    7th     1st
# 4      4             Charmander  bho     Fire     NaN    309  39      52       43       60       50     65           1      False  2nd    7th     1st
# ..   ...                    ...  ...      ...     ...    ...  ..     ...      ...      ...      ...    ...         ...        ...  ...    ...     ...
# 795  719                Diancie  bho     Rock   Fairy    600  50     100      150      100      150     50           6       True  2nd    7th     1st
# 796  719    DiancieMega Diancie  bho     Rock   Fairy    700  50     160      110      160      110    110           6       True  2nd    7th     1st
# 797  720    HoopaHoopa Confined  bho  Psychic   Ghost    600  80     110       60      150      130     70           6       True  2nd    7th     1st
# 798  720     HoopaHoopa Unbound  bho  Psychic    Dark    680  80     160       60      170      130     80           6       True  2nd    7th     1st
# 799  721              Volcanion  bho     Fire   Water    600  80     110      120      130       90     70           6       True  2nd    7th     1st

# [800 rows x 17 columns]

# AGGIUNGERE CON LOC[:, "Nome"] = valore
# dico prendi tutte le righe di "ColonnaNuova", visto che ColonnaNuova non esiste, la crea e la aggiunge in coda
df.loc[:,"ColonnaNuova"] = "ujcudhu"
print(df)

#       ID                   Name Nome   Type 1  Type 2  Total  HP  Attack  Defense  Sp. Atk  Sp. Def  Speed  Generation  Legendary  Wii Switch Gameboy ColonnaNuova
# 0      1              Bulbasaur  bho    Grass  Poison    318  45      49       49       65       65     45           1      False  2nd    7th     1st      ujcudhu
# 1      2                Ivysaur  bho    Grass  Poison    405  60      62       63       80       80     60           1      False  2nd    7th     1st      ujcudhu
# 2      3               Venusaur  bho    Grass  Poison    525  80      82       83      100      100     80           1      False  2nd    7th     1st      ujcudhu
# 3      3  VenusaurMega Venusaur  bho    Grass  Poison    625  80     100      123      122      120     80           1      False  2nd    7th     1st      ujcudhu
# 4      4             Charmander  bho     Fire     NaN    309  39      52       43       60       50     65           1      False  2nd    7th     1st      ujcudhu
# ..   ...                    ...  ...      ...     ...    ...  ..     ...      ...      ...      ...    ...         ...        ...  ...    ...     ...          ...
# 795  719                Diancie  bho     Rock   Fairy    600  50     100      150      100      150     50           6       True  2nd    7th     1st      ujcudhu
# 796  719    DiancieMega Diancie  bho     Rock   Fairy    700  50     160      110      160      110    110           6       True  2nd    7th     1st      ujcudhu
# 797  720    HoopaHoopa Confined  bho  Psychic   Ghost    600  80     110       60      150      130     70           6       True  2nd    7th     1st      ujcudhu
# 798  720     HoopaHoopa Unbound  bho  Psychic    Dark    680  80     160       60      170      130     80           6       True  2nd    7th     1st      ujcudhu
# 799  721              Volcanion  bho     Fire   Water    600  80     110      120      130       90     70           6       True  2nd    7th     1st      ujcudhu

# [800 rows x 18 columns]

# AGGIUNGERE CON ASSIGN (nome = valore)
df = df.assign(ColonnaNuova = "qwerty") # prende la colonna "ColonnaNuova" e imposta per tutte le righe il valore "qwerty"
print(df)

#       ID                   Name Nome   Type 1  Type 2  Total  HP  Attack  Defense  Sp. Atk  Sp. Def  Speed  Generation  Legendary  Wii Switch Gameboy ColonnaNuova
# 0      1              Bulbasaur  bho    Grass  Poison    318  45      49       49       65       65     45           1      False  2nd    7th     1st       qwerty
# 1      2                Ivysaur  bho    Grass  Poison    405  60      62       63       80       80     60           1      False  2nd    7th     1st       qwerty
# 2      3               Venusaur  bho    Grass  Poison    525  80      82       83      100      100     80           1      False  2nd    7th     1st       qwerty
# 3      3  VenusaurMega Venusaur  bho    Grass  Poison    625  80     100      123      122      120     80           1      False  2nd    7th     1st       qwerty
# 4      4             Charmander  bho     Fire     NaN    309  39      52       43       60       50     65           1      False  2nd    7th     1st       qwerty
# ..   ...                    ...  ...      ...     ...    ...  ..     ...      ...      ...      ...    ...         ...        ...  ...    ...     ...          ...
# 795  719                Diancie  bho     Rock   Fairy    600  50     100      150      100      150     50           6       True  2nd    7th     1st       qwerty
# 796  719    DiancieMega Diancie  bho     Rock   Fairy    700  50     160      110      160      110    110           6       True  2nd    7th     1st       qwerty
# 797  720    HoopaHoopa Confined  bho  Psychic   Ghost    600  80     110       60      150      130     70           6       True  2nd    7th     1st       qwerty
# 798  720     HoopaHoopa Unbound  bho  Psychic    Dark    680  80     160       60      170      130     80           6       True  2nd    7th     1st       qwerty
# 799  721              Volcanion  bho     Fire   Water    600  80     110      120      130       90     70           6       True  2nd    7th     1st       qwerty

# [800 rows x 18 columns]

print()
# rimuovere con drop, del e pop

# RIMUOVERE CON DROP
df.drop("Legendary", inplace=True, axis=1) #asse 1 indica l'asse delle colonne, asse 0 quello delle righe, inplace=True indica che ci stiamo riferendo a quello specifico dataframe se no ne creerebbe una copia
print(df)

# RIMUOVERE CON DEL
del df["Generation"]
print(df)

# RIMUOVERE CON POP
colPop = df.pop("Name") # colonna che vogliamo eliminare
print(df.head(2))
print(colPop.head(2)) #per visualizzare cosa ha eliminato, per salvare le cose che abbiamo eliminato

print()
# muovere on print loc iloc reverse, subset di colonne, df.columns.tolist()

# MUOVERE UNA COLONNA ON PRINT(cioè in maniera non permanente) con loc iloc reverse
# LOC
print(df.loc[:, ["Type 1", "Nome", "ID", "Total"]]) #sposto le colonne usando il loro nome
# che si può scrivere anche più semplicemente così:
print(df[["Type 1", "Nome", "ID", "Total"]])

print()

# ILOC
print(df.iloc[:,[1,3,5,4,2]]) #sposto le colonne usando il loro indice

# REVERESE
# columns = list(df.columns) #prendo tutte le colonne del mio df e le metto in una lista
# oppure più semplice e veloce:
columns = df.columns.to_list() #prendo tutte le colonne del mio df e le metto in una lista
columns.reverse()

# df = df[columns] aggiungendo questo passaggio possiamo anche cambiare l'ordine delle colonne in modo permanente
# print(df)

print(df[columns]) # mi dà come risultato le colonne invertite
