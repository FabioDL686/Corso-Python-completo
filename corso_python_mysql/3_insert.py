# pylint: disable=line-too-long, invalid-name, trailing-whitespace

"""Questo foglio spiega come inserire dati in tabelle mysql in python."""

import mysql.connector

db = mysql.connector.connect(
    host="localhost",
    user="root",
    password="Lecce2024",
    database="pysql"
)

# sql = statement (cioè la "frase" che scriviamo)
# query = quando attuiamo lo statemet e quindi interroghiamo il db
# con cursor eseguiamo le cose nel nostro database
# con commit diciamo di eseguire effettivamente tutto quello che abbiamo fatto con cursor

# INSERIMENTO SINGOLO
# se cambio i dati delle insert, posso runnare il comando quante volte voglio, un cliente per volta

# cursor = db.cursor()
# sql = "INSERT INTO clienti (nome, cognome) VALUES (%s,%s)"
# values = ("Marco", "Verdi")
# cursor.execute(sql, values)

# db.commit()

# INSERIMENTO MULTIPLO
# cursor = db.cursor()
# sql = "INSERT INTO clienti (nome, cognome) VALUES (%s,%s)"
# values = [
#     ("Anna", "Neri"),
#     ("Paolo", "Marrone"),
#     ("Luisa", "Ciano"),
#     ("Giovanni", "Viola")
#     ]
# cursor.executemany(sql, values)

# db.commit()

# RICEVERE ID DELLA RIGA INSERITA
cursor = db.cursor()
sql = "INSERT INTO clienti (nome, cognome) VALUES (%s,%s)"
values = ("Aldo", "Gialli")
cursor.execute(sql, values)

db.commit()

print("ID ultima riga inserita: ", cursor.lastrowid)
# ID ultima riga inserita:  7