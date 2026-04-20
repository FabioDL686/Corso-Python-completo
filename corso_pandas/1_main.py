# pylint: disable=line-too-long, invalid-name, trailing-whitespace
"""Questo modulo spiega la libreria pandas in Python."""

# pandas è una libreria (costruita su numpy*) per quanto riguarda: analisi dati, manipolazione dati e visualizzazione dati (per la visualizzazione dobbiamo lavorare anche con la libreria matplotlib)

# documentazione ufficiale di pandas su: https://pandas.pydata.org/docs/user_guide/index.html#user-guide

# controlliamo se abbiamo già installato pandas, se non lo abbiamo lo installiamo da terminale:
# per controllare se lo abbiamo o vedere quale versione abbiamo installato: pip show pandas
# per scaricarlo: pip install pandas

# installiamo anche l'estensione "Excel Viewer" che ci servirà successivamente per visualizzare i file csv in formato tabellare come appunto excel

import pandas as pd

# creo un dataset, che è nel partico un dict con chiave mesi e valore i nomi dei mesi, e una chiave giorni con valore il numero dei giorni di ogni mese
ds = {
    'Mesi':['Gennaio', 'Febbraio', 'Marzo', 'Aprile', 'Maggio', 'Giugno', 'Luglio', 'Agosto', 'Settembre', 'Ottobre', 'Novembre', 'Dicembre'],
    'Giorni': [31, 28, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31]
}

# df = dataframe / pd.DataFrame perchè prendo la funzione DataFrame da pandas e ci metto dentro ds che è il dataset che abbiamo appena creato
df = pd.DataFrame(ds)
print(df) # un dict tradotto in dataframe diventa una tabella
