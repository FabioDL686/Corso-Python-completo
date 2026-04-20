# pylint: disable=line-too-long, invalid-name, trailing-whitespace

"""Questo foglio spiega come lavorare con data e ora nei grafici con matplotlib."""

from datetime import datetime
from matplotlib import pyplot as plt
from matplotlib import dates as mpl_dates

# importare anche timedelta eventualmente per fare operazioni con le date
# mpl_dates per non confonderci con le date di datetime

plt.style.use("ggplot")

x = [
    datetime(2022,1,10),
    datetime(2022,1,15),
    datetime(2022,1,20),
    datetime(2022,1,25),
    datetime(2022,1,30)
]

y = [3,6,2,9,5]

plt.plot_date(x,y, linestyle="solid")
# linestyle="solid", sostituisce i puntini con delle linee

# come rendere le date più leggibili (gcf = get current figure, cioè prende tutta la figura attuale)
plt.gcf().autofmt_xdate() # ruota le date e le sistema automaticamente sull’asse X

# come formattare le date (gca = get current axis, per prendere tutta l'asse che ci interessa)
date_formattate = mpl_dates.DateFormatter("%d %B %Y")
plt.gca().xaxis.set_major_formatter(date_formattate)
# xaxis = vale a dire che stiamo lavorando sull'asse x
# set_major_formatter(date_formattate), in questo metodo per la formattazione delle date passiamo date_formattate
# date_formattate = mpl_dates.DateFormatter("%d %B %Y"), specifichiamo come vogliamo che siano formattate le nostre date (in questo caso ("%d %B %Y") sarà 13 January 2022)

plt.title("Nome del grafico")
plt.show()
