# pylint: disable=line-too-long, invalid-name, trailing-whitespace
"""Questo foglio spiega come iterare i dataframe in pandas."""

# iteritems key:value (iteritems è stato deprecato ora si usa items())
# iterrows index:row
# itertuples
import pandas as pd
# df = pd.read_csv("corsopandas/pokemon.csv").head(1)

# ITEMS
# for key,value in df.items():
#     print(key)

# ID
# Name
# Type 1
# Type 2
# Total
# HP
# Attack
# Defense
# Sp. Atk
# Sp. Def
# Speed
# Generation
# Legendary

print()
# for key,value in df.items():
#     print(value)

# 0    1
# Name: ID, dtype: int64
# 0    Bulbasaur
# Name: Name, dtype: object
# 0    Grass
# Name: Type 1, dtype: object
# 0    Poison
# Name: Type 2, dtype: object
# 0    318
# Name: Total, dtype: int64
# 0    45
# Name: HP, dtype: int64
# 0    49
# Name: Attack, dtype: int64
# 0    49
# Name: Defense, dtype: int64
# 0    65
# Name: Sp. Atk, dtype: int64
# 0    65
# Name: Sp. Def, dtype: int64
# 0    45
# Name: Speed, dtype: int64
# 0    1
# Name: Generation, dtype: int64
# 0    False
# Name: Legendary, dtype: bool

print()
# for key,value in df.items():
#     print(key,value)

# ID 0    1
# Name: ID, dtype: int64
# Name 0    Bulbasaur
# Name: Name, dtype: object
# Type 1 0    Grass
# Name: Type 1, dtype: object
# Type 2 0    Poison
# Name: Type 2, dtype: object
# Total 0    318
# Name: Total, dtype: int64
# HP 0    45
# Name: HP, dtype: int64
# Attack 0    49
# Name: Attack, dtype: int64
# Defense 0    49
# Name: Defense, dtype: int64
# Sp. Atk 0    65
# Name: Sp. Atk, dtype: int64
# Sp. Def 0    65
# Name: Sp. Def, dtype: int64
# Speed 0    45
# Name: Speed, dtype: int64
# Generation 0    1
# Name: Generation, dtype: int64
# Legendary 0    False
# Name: Legendary, dtype: bool

# items() quindi prende le righe come un dict

# ITERROWS
print()
# df = pd.read_csv("corsopandas/pokemon.csv").head(10)

# for index,row in df.iterrows():
#     print(index)

# 0
# 1
# 2
# 3
# 4
# 5
# 6
# 7
# 8
# 9

df = pd.read_csv("corsopandas/pokemon.csv").head(1)

for index,row in df.iterrows():
    print(row)

# ID                    1
# Name          Bulbasaur
# Type 1            Grass
# Type 2           Poison
# Total               318
# HP                   45
# Attack               49
# Defense              49
# Sp. Atk              65
# Sp. Def              65
# Speed                45
# Generation            1
# Legendary         False
# Name: 0, dtype: object

print()
for index,row in df.iterrows():
    print(index,row)

# 0 ID                    1
# Name          Bulbasaur
# Type 1            Grass
# Type 2           Poison
# Total               318
# HP                   45
# Attack               49
# Defense              49
# Sp. Atk              65
# Sp. Def              65
# Speed                45
# Generation            1
# Legendary         False
# Name: 0, dtype: object

print()
# ITERTUPLES
for row in df.itertuples():
    print(row)

# Pandas(Index=0, ID=1, Name='Bulbasaur', _3='Grass', _4='Poison', Total=318, HP=45, Attack=49, Defense=49, _9=65, _10=65, Speed=45, Generation=1, Legendary=False)
# _3='Grass', _4='Poison' in questi due casi, pandas non riesce a leggere i nomi delle colonne che hanno sapzi o altro e quindi li numera in automatico, per risolvere questo problema basta rinominare le ccolonne (da Type 1 a Type1 ad esempio)

# con l'iterazione non modifichiamo i dati, ma semplicemente leggiamo i dati, questo perchè l'iterazione ci crea una copia dei dati originali, quindi eventuali modifiche non avranno effetto sui dati originali (mentre se si vogliono modificare i dati originali si usano le viste)
# vediamo un esempio:
for index,row in df.iterrows():
    if(index == 0): # ossia Bulbasaur
        row['Name'] = 'Blubasaura' # modificalo in Blubasaura
    print(row) # cambio effettuato in Blubasaura

print(df.head(1)) # se noi però stampiamo dai dati originali sarà rimasto Bulbasaur
