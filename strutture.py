
#list   dinamiche in dimensioni e nei valori
fatture =[500,1500,1600,850,700]

numeroDiElementi= len(fatture)

print(numeroDiElementi)

print(fatture[1])

print("---------------")

for importo in fatture:
    print(importo)

indici = range(0,len(fatture))

for posizione in indici:
    print(posizione, "-", fatture[posizione])


fatture.sort()
print(fatture)

print(fatture[1])


fatture[1]=3650

print(fatture)

#aggiungere elementi alla lista
fatture.append(296)
print(fatture)

print(fatture[0:3])

print(fatture[-1])

#rimuovere
fatture.remove(1500)
print(fatture)

'''
fatture.append("Firenze")
fatture.append(True)
print(fatture)

fatture.sort()
'''


citta=["Firenze","Bologna","Ancona","Palermo"]
citta.sort()
print(citta)

fatture.append(["Bari","Milano","Livorno"])
print(fatture)

for imp in fatture:
    print(imp)

print(fatture[5][2])


fatture2=[6000,8000,4520,2850]

print("-------------accoda-----------")
'''
for importo in fatture2:    #programmazione imperativa
    print(importo)
    fatture.append(importo)

for imp in fatture:
    print(imp)

#print(fatture)
'''


fatture.extend(fatture2)    #programmazione funzionale
for imp in fatture:
    print(imp)




#TUPLA OGGETTO DI TIPO STATICO IN DIMENSIONE
print("-------TUPLA---------")
sports=("Calcio","Nuoto","Rugby","Basket")  #,True,1500,[50,90,10])

print(sports[1])

print(len(sports))

#sports[1]="Tennis"

sportOrdinati = sorted(sports)
print(sportOrdinati)


#SET   #non accetta valori duplicati
citta ={"Palermo","Pescara","Latina","Livorno","Pescara"}

print(citta)

citta.add("Ancona")
#citta.add(True)

citta.add("Livorno")


cittaOrdinate = sorted(citta)

print(cittaOrdinate)



print("------------dictionary/json--------")
persona = {"nomePersona":"Mario","cognomePersona":"Rossi","Anni":49}
print(persona)

persona['Indirizzo']="Via Roma, 15"
print(persona)

print(persona['nomePersona'])

for chiave in persona:
    #print(chiave)
    print("Il valore della chiave", chiave , "è:", persona[chiave])


persona2 = {"nomePersona":"Giuseppe","cognomePersona":"Verdi","Anni":35}

anagrafica = [persona,persona2]
for people in anagrafica:
    print(people)


anagrafica ="Dario:Gialli:Viale Roma 44:29:Savona"
nuovaAnagrafica = anagrafica.split(":")  #divide la stringa in tante posizione di una nuova lista
#ogni posizione è divisa dal carattare che HO DECISO (:)
print(nuovaAnagrafica)

for dato in nuovaAnagrafica:
    print(dato)

print("Fine programma")
