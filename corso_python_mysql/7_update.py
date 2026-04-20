# pylint: disable=line-too-long, invalid-name, trailing-whitespace

"""Questo foglio spiega come modificare e aggiornare dati in tabelle mysql in python."""

import mysql.connector

db = mysql.connector.connect(
    host="localhost",
    user="root",
    password="Lecce2024",
    database="pysql"
)

cursor = db.cursor()

# sql = "UPDATE clienti SET nome = 'Geronimo' WHERE id = 2"
# cursor.execute(sql)
# db.commit()

# oppure:
# sql = "UPDATE clienti SET nome = 'Orazio' WHERE nome = 'Geronimo'"
# cursor.execute(sql)
# db.commit()

# oppure
# sql = "UPDATE clienti SET nome = %s WHERE id = %s"
# valori = ("Gigio", 6)
# cursor.execute(sql, valori)
# db.commit()

# oppure
# se ci arrivano dei dati ad esempio dal front end
nome = "Leonardo"
id = 6

sql = "UPDATE clienti SET nome = %s WHERE id = %s"
valori = (nome, id)
cursor.execute(sql, valori)
db.commit()
# quindi la prima variabile %s prenderà la prima variabile da valori (nome)
# invece la seconda variabile %s prenderà la prima variabile da valori (id)

print("Righe modificate: ", cursor.rowcount)