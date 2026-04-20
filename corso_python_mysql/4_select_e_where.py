# pylint: disable=line-too-long, invalid-name, trailing-whitespace

"""Questo foglio spiega come effettuare select in tabelle mysql in python."""

import mysql.connector

db = mysql.connector.connect(
    host="localhost",
    user="root",
    password="Lecce2024",
    database="pysql"
)

cursor = db.cursor()
# sql = "SELECT * FROM clienti"
# oppure:
# sql = "SELECT id, cognome FROM clienti"
# oppure:
# sql = "SELECT nome, cognome FROM clienti"
# oppure
# sql = "SELECT * FROM clienti WHERE nome = 'Marco'"
# oppure
# sql = "SELECT * FROM clienti WHERE nome = 'Marco' AND cognome = 'Verdi'"
# oppure
sql = "SELECT * FROM clienti WHERE nome = 'Marco' OR cognome = 'Rossi'"
cursor.execute(sql)
result = cursor.fetchall() #result è il risultato della query, fetchall prende tutte le righe
# result = cursor.fetchone() #solo la prima riga

# PER FETCHONE
# print(result)
# (1, 'Luca', 'Rossi')

# PER FETCHALL
for riga in result:
    print(riga)

# tutte le righe del db:
# (1, 'Luca', 'Rossi')
# (2, 'Marco', 'Verdi')
# (3, 'Anna', 'Neri')
# (4, 'Paolo', 'Marrone')
# (5, 'Luisa', 'Ciano')
# (6, 'Giovanni', 'Viola')
# (7, 'Aldo', 'Gialli')