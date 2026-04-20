# pylint: disable=line-too-long, invalid-name, trailing-whitespace

"""Questo foglio spiega come eliminare tabelle mysql in python."""

import mysql.connector

db = mysql.connector.connect(
    host="localhost",
    user="root",
    password="Lecce2024",
    database="pysql"
)

cursor = db.cursor()

# sql = "CREATE TABLE temporanea (nome_colonna VARCHAR(255), secondo_nome VARCHAR(255))"

sql = "DROP TABLE IF EXISTS temporanea"
cursor.execute(sql)