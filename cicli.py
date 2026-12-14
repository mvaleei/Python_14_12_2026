


'''
nominativo ="Mario Rossi"

for variabileTemporanea in nominativo:
    print(variabileTemporanea)
    if variabileTemporanea == "a":
        print("Ti trovi nella prima lettera dell'alfabeto")
'''



'''
ripeti="s"
while ripeti =="s":
    print("Ti trovi nel ciclo while")
    ripeti = input("Vuoi effettuare un altro ciclo while?")
'''

'''
datiRange = range(0,5)
print(datiRange)

for numeroLetto in datiRange:
    print(numeroLetto)
'''


nominativo ="Mario Rossi"
print(nominativo[4])

print(nominativo[0:4])

nuoviCaratteri =nominativo[1:7]
print(nuoviCaratteri)

print(nominativo[-1])

lunghezzaStringa = len(nominativo)
print(lunghezzaStringa)


dato = input("In quale città sei nato")
for lettera in dato:
    print(lettera)

numeroCaratteri = range(0,len(dato))

for numero in numeroCaratteri:
    print("La lettera che si trova nella posizione:", numero, "è:" , dato[numero])
