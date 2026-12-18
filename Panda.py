


#pip install pandas
#pip install openpyxl   #per importare il file excel nativo

import pandas as pd
import openpyxl

'''
#importiamo i dati dal servizio
import requests

url ="https://jsonplaceholder.typicode.com/users"

risposta = requests.get(url).json()

#print(risposta)
#creare un oggetto dataframe(pandas) dai dati presi dal servizio
oggettoPandas= pd.DataFrame(risposta,columns=["name","username",'email','id'])


#importiamo i dati dal file csv
datiFile = pd.read_csv("FattureVirgola.csv",header=0,sep=',')



#importiamo un file excel
fileLetto = pd.read_excel("Fatture.xlsx")



#controlliamo il tipo di dato
print(type(risposta))   #formato originale del dato caricato dal servizio
print(type(oggettoPandas))
print(type(datiFile))
print(type(fileLetto))
'''

datiFile = pd.read_csv("FattureVirgola.csv",header=0,sep=',')


#print(datiFile)

#dataframe è una tabella formata da colonne e righe


soloUnaColonna = datiFile["nome"]
#print(soloUnaColonna)
#print(type(soloUnaColonna))

dataFrameNuovo = datiFile[ ["nome","Importo"] ]
#print(dataFrameNuovo)
#print(type(dataFrameNuovo))

#datiFile["Utente"]= "MRossi"
#print(datiFile)


datiFile["BuonFatturato"] = datiFile["Importo"] >= 3000

#print(datiFile)

datiFile["Ivato"] = datiFile["Importo"] +  datiFile["Importo"]*22/100
#print(datiFile)

dimensione = datiFile.shape
#print(dimensione)
#print(type(dimensione))

#print(datiFile.head()) #le prime 5 righe del dataframe
#print(datiFile.tail())  #le ultime 5 righe del dataframe



# select max(importo) from dati file group by  cognome
datiRaggruppati = datiFile.groupby('cognome')["Importo"].describe()  #.mean() #.min() #.max()
#print(datiRaggruppati)

print(datiFile["Data"][1])
datiFile.loc[1,"cognome"]="Arancioni"
#print(datiFile)

datiFile.to_excel("Scritto.xlsx",sheet_name="Python")


#creiamo una mascheraper ottenere SOLO i dati in base a dei filtri
maschera = datiFile["BuonFatturato"] == False

datiModificati = datiFile[maschera]

print(datiModificati)

print(type(datiModificati))

datiModificati.to_excel("Marketing.xlsx", sheet_name="Scarso Fatturato")


