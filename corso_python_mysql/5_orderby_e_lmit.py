# pylint: disable=line-too-long, invalid-name, trailing-whitespace

"""Questo foglio spiega come ordinare dati in tabelle mysql in python."""

import mysql.connector

db = mysql.connector.connect(
    host="localhost",
    user="root",
    password="Lecce2024",
    database="pysql"
)

cursor = db.cursor()

# ORDER BY (per ordinare)
# sql = "SELECT * FROM clienti ORDER BY nome"
# sql = "SELECT * FROM clienti ORDER BY cognome"
# sql = "SELECT * FROM clienti ORDER BY nome DESC"
# sql = "SELECT * FROM clienti ORDER BY cognome DESC"

# LIMIT (per limitare le righe di risultato della query)
# sql = "SELECT * FROM clienti LIMIT 4"

# LIMIT e ORDER BY 
sql = "SELECT * FROM clienti ORDER BY nome LIMIT 4"

cursor.execute(sql)
result = cursor.fetchall()

for riga in result:
    print(riga)

# LIMIT 1 è uguale a FETCHONE ma è più veloce perchè non analizza tutta la tabella prima di dare il risultato