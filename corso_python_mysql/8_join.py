# pylint: disable=line-too-long, invalid-name, trailing-whitespace

"""Questo foglio spiega come fare le join dei dati in tabelle mysql in python."""

import mysql.connector

db = mysql.connector.connect(
    host="localhost",
    user="root",
    password="Lecce2024",
    database="pysql"
)

cursor = db.cursor()

# sql = "UPDATE clienti SET citta = 1 WHERE id = 5"
# cursor.execute(sql)
# db.commit()

# cursor.execute("CREATE TABLE citta(id INT AUTO_INCREMENT PRIMARY KEY, nome_citta VARCHAR(255))")

# sql = "INSERT INTO citta (nome_citta) VALUES (%s)"
# values = [
#     ("Milano",),
#     ("Roma",),
#     ("Napoli",),
#     ("Torino",)
#     ]
# cursor.executemany(sql, values)

# db.commit()

# \ servono per andare a capo senza andare in errore

# JOIN
# sql = "SELECT \
#     nome, cognome, citta.nome_citta \
#     FROM clienti \
#     INNER JOIN citta ON clienti.citta = citta.id"

# LEFT JOIN
# sql = "SELECT \
#     nome, cognome, citta.nome_citta \
#     FROM clienti \
#     LEFT JOIN citta ON clienti.citta = citta.id"

# RIGHT JOIN
sql = "SELECT \
    nome, cognome, citta.nome_citta \
    FROM clienti \
    RIGHT JOIN citta ON clienti.citta = citta.id"

cursor.execute(sql)
result = cursor.fetchall()

for riga in result:
    print(riga)

# ('Orazio', 'Verdi', 'Milano')
# ('Anna', 'Neri', 'Roma')
# ('Luisa', 'Ciano', 'Milano')

# LEFT JOIN
# ('Orazio', 'Verdi', 'Milano')
# ('Anna', 'Neri', 'Roma')
# ('Luisa', 'Ciano', 'Milano')
# ('Gigio', 'Viola', None)
# ('Aldo', 'Gialli', None)

# RIGHT JOIN
# ('Luisa', 'Ciano', 'Milano')
# ('Orazio', 'Verdi', 'Milano')
# ('Anna', 'Neri', 'Roma')
# (None, None, 'Napoli')
# (None, None, 'Torino')