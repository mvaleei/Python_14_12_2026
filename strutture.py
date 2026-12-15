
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



print("Fine programma")
