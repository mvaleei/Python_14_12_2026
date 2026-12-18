

import pandas as pd

import matplotlib.pyplot as plt


#carichiamo i dati
datiFile = pd.read_csv("Fatturazionen1.csv", header=0)

#print(datiFile)
'''
y = datiFile["importo"]
x = range(0, len(y))
#print(y)
#print(x)


plt.figure(figsize=(7,4))
plt.plot(x,y)

#etichette
plt.xlabel("Asse x - Fatture")
plt.ylabel("Asse y = Importo fattura")

#titolo
plt.title("Fatturato annuo")

plt.show()
'''

plot =  datiFile.plot(title="Fatturato", kind='scatter', c='blue', x='citta', y='importo')
plt.show()

#esempi:
#https://matplotlib.org/stable/gallery/index.html


