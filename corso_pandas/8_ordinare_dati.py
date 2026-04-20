# pylint: disable=line-too-long, invalid-name, trailing-whitespace
"""Questo foglio spiega come ordinare i dati dei dataframe in pandas."""

import pandas as pd

df = pd.read_csv("corsopandas/pokemon.csv")
# quando usiamo funzioni per ordinare, quello che ci ritorna è un altro dataframe, perciò dobbiamo andare a raccoglierlo

# PER INDEX
# sdfi = sorted data frame (index)
sdfi = df.sort_index()
print(sdfi.head(3))

#    ID       Name Type 1  Type 2  ...  Sp. Def  Speed  Generation  Legendary
# 0   1  Bulbasaur  Grass  Poison  ...       65     45           1      False
# 1   2    Ivysaur  Grass  Poison  ...       80     60           1      False
# 2   3   Venusaur  Grass  Poison  ...      100     80           1      False

# [3 rows x 13 columns]

# con sdf = df.sort_index(ascending=False)
#       ID                 Name   Type 1  ... Speed  Generation  Legendary
# 799  721            Volcanion     Fire  ...    70           6       True
# 798  720   HoopaHoopa Unbound  Psychic  ...    80           6       True
# 797  720  HoopaHoopa Confined  Psychic  ...    70           6       True

# [3 rows x 13 columns]

# PER VALORE
# sdfv = sorted data frame (values) 
# con sort_values dobbiamo specificare per che colonna vogliamo ordinare
sdfv = df.sort_values(by="Name") # parte dalla A, se aggiungo (by="Name", ascending=False) partirà dalla Z 
print(sdfv.head(3))

#       ID                     Name   Type 1  ... Speed  Generation  Legendary
# 510  460                Abomasnow    Grass  ...    60           4      False
# 511  460  AbomasnowMega Abomasnow    Grass  ...    30           4      False
# 68    63                     Abra  Psychic  ...    90           1      False

# [3 rows x 13 columns]

# PER PIU COLONNE
# sdfc = sorted data frame (columns) 
sdfc = df.sort_values(by=["Total", "HP"]) #se li vogliamo dal più grande al più piccolo: sdfc = df.sort_values(by=["Total", "HP"], ascending=False)  
print(sdfc[["Name","Total", "HP"]].head(5)) 

#           Name  Total  HP
# 206    Sunkern    180  30
# 322    Azurill    190  50
# 446  Kricketot    194  37
# 16      Weedle    195  40
# 13    Caterpie    195  45

# manda a schermo solo i primi 5 con nome, totale e hp, ordinati per totale e hp (ovviamente la colonna hp verrà ordinata anche essa dal più piccolo al più grande ma solo quando nella colonna totale ci saranno due valori uguali)

print()
sdfc = df.sort_values(by=["Total", "HP"], ascending=[False, True]) #il primo ascending False ordina i Total, il secondo ascending True ordina gli HP
print(sdfc[["Name","Total", "HP"]].head(10))

#                         Name  Total   HP
# 426    RayquazaMega Rayquaza    780  105
# 163      MewtwoMega Mewtwo X    780  106
# 164      MewtwoMega Mewtwo Y    780  106
# 422      KyogrePrimal Kyogre    770  100
# 424    GroudonPrimal Groudon    770  100
# 552                   Arceus    720  120
# 796      DiancieMega Diancie    700   50
# 413  MetagrossMega Metagross    700   80
# 418        LatiasMega Latias    700   80
# 420        LatiosMega Latios    700   80
