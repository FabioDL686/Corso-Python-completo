Pylint è uno degli strumenti più popolari per l'analisi statica del codice Python. In termini semplici, è un "correttore di bozze" automatico che legge il tuo codice senza eseguirlo per trovare errori, bug potenziali e, soprattutto, violazioni degli standard stilistici.

In questo progetto, all'inizio di ogni foglio di lavoro prima di iniziare a lavorare, scriveremo qualcosa del tipo:
# pylint: disable=line-too-long, invalid-name, trailing-whitespace

"""Questo foglio spiega come installare numpy."""

Quando scriviamo quelle righe all'inizio del file, stiamo dando delle istruzioni specifiche a Pylint per dirgli: "So che qui ci sono delle piccole imperfezioni, ma ignorale e non segnalarmele come errori (o warning più precisamente)".

-Cosa significano quei comandi specifici?
La riga # pylint: disable=line-too-long, invalid-name, trailing-whitespace serve a disattivare degli avvisi (warning) che altrimenti comparirebbero nei report di analisi. Ecco cosa fa ciascuna funzione nel dettaglio:

1) line-too-long: Di default, Pylint segnala come errore le righe di codice che superano i 100 caratteri. Disabilitandolo, possiamo scrivere righe lunghe quanto vogliamo senza ricevere avvisi.

2) invalid-name: Python ha delle convenzioni precise per i nomi (es. le variabili dovrebbero essere minuscole_con_underscore, le costanti TUTTO_MAIUSCOLO). Se usiamo nomi brevi come i, x, df o nomi che non seguono lo standard, Pylint si lamenterebbe. Questa opzione silenzia quel controllo.

3) trailing-whitespace: Segnala la presenza di spazi vuoti invisibili alla fine di una riga o su righe vuote. Spesso sono fastidiosi perché sporcano la cronologia delle modifiche, ma con questa istruzione Pylint smetterà di evidenziarli.

-Perché si mettono all'inizio del file?
Inserendo quel commento in cima al foglio, le regole vengono applicate a tutto il file. Se lo avessimo messo accanto a una specifica riga di codice, avrebbe avuto effetto solo su quella riga.

-La Docstring: """Questo foglio spiega..."""
Subito sotto i comandi di Pylint, abbiamo inserito una Docstring (stringa di documentazione). In Python, è buona norma iniziare ogni modulo o script con una spiegazione di cosa fa quel file.
Pylint apprezza molto le Docstring: se la omettessimo, riceveremmo un altro avviso chiamato missing-module-docstring.

-Come funziona il processo di analisi?
Il diagramma sopra (concettuale) mostra come Pylint prenda il codice sorgente, lo confronti con le sue regole predefinite e generi un report. Le istruzioni # pylint: disable agiscono come un filtro che blocca i messaggi che non ci interessano prima che arrivino al report finale.

-Si potrebbe configurare Pylint in modo permanente (tramite un file .pylintrc) così da non dover scrivere quelle righe in ogni foglio di lavoro-