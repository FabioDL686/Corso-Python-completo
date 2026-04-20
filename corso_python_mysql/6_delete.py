# pylint: disable=line-too-long, invalid-name, trailing-whitespace

"""Questo foglio spiega come eliminare dati in tabelle mysql in python."""

import mysql.connector

db = mysql.connector.connect(
    host="localhost",
    user="root",
    password="Lecce2024",
    database="pysql"
)

cursor = db.cursor()

# sql = "DELETE FROM clienti WHERE nome = 'Luca'"
# cursor.execute(sql)
# db.commit()

# oppure:
# sql = "DELETE FROM clienti WHERE nome = %s AND cognome = %s" # parametro
# valore = ("Paolo","Marrone") # tupla di un solo elemento perchè abbiamo solo il valore nome
# cursor.execute(sql, valore)
# db.commit()

# oppure:
nome = "Paolo"

sql = "DELETE FROM clienti WHERE nome = %s" # parametro
valore = (nome,) # tupla di un solo elemento perchè abbiamo solo il valore nome
cursor.execute(sql, valore)
db.commit()

print("Numero di righe cancellate: ", cursor.rowcount)
# Numero di righe cancellate:  0