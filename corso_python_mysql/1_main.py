# pylint: disable=line-too-long, invalid-name, trailing-whitespace

"""Questo foglio spiega come installare mysql in python."""

# python -m pip install mysql-connector-python
import mysql.connector

# queste sono le credenziali che ho usato quando ho installato mysql la prima volta
connessione = mysql.connector.connect(
    host="localhost",
    user="root",
    password="Lecce2024"
)

print(connessione)