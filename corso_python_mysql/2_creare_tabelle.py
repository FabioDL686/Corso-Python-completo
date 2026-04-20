# pylint: disable=line-too-long, invalid-name, trailing-whitespace

"""Questo foglio spiega come creare tabelle mysql in python."""

import mysql.connector

# db = mysql.connector.connect(
#     host="localhost",
#     user="root",
#     password="Lecce2024"
# )

# il cursor è da intendere proprio come se fosse un cursore appunto che ci permette di andare dove indichiamo
# cursor = db.cursor()
# cursor.execute("CREATE DATABASE pysql") # crea il db la prima volta che viene runnato

# facciamo un controllo nel caso in cui il db già esiste
# cursor.execute("SHOW DATABASES")

# ci mostra tutti i db che abbiamo già
# for x in cursor:
#     print(x)

# ('information_schema',)
# ('mysql',)
# ('performance_schema',)
# ('pysql',)
# ('segreteria',)
# ('sys',)

# colleghiamoci al db appena creato:
db = mysql.connector.connect(
    host="localhost",
    user="root",
    password="Lecce2024",
    database="pysql"
)

cursor = db.cursor()
# lo runno solo una volta e poi lo commento
# cursor.execute("CREATE TABLE clienti(id INT AUTO_INCREMENT PRIMARY KEY, nome VARCHAR(255))")
# cursor.execute("SHOW TABLES")
# for x in cursor:
#     print(x)

# ('clienti',)

# ora vogliamo aggiungere una nuova colonna alla tabella:
# cursor.execute("ALTER TABLE clienti ADD COLUMN cognome VARCHAR(255)")
# db.commit()

# ora controlliamo che la modifica sia andata a buon fine:
cursor.execute("DESCRIBE clienti")
for x in cursor:
    print(x)

# ('id', 'int', 'NO', 'PRI', None, 'auto_increment')
# ('nome', 'varchar(255)', 'YES', '', None, '')
# ('cognome', 'varchar(255)', 'YES', '', None, '')
