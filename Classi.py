

#creiamo la classe
class pennarello:
    colore="grigio"
    testo="Pen start"
    lunghezza=12


    #costruttore
    def __init__(self, coloreRicevuto,testoRicevuto):
        self.colore=coloreRicevuto
        self.testo=testoRicevuto

    def riepilogo(self):
        return self.colore + "-" + self.testo + "-" + str(self.lunghezza)



    def controllaTestoLunghezza(self):
        if len(self.testo)>10:
            return "Testo troppo lungo"
        else:
            return "OTTIMO"

'''
pennaNera = pennarello()
pennaRossa = pennarello()
print(pennaRossa.colore)
print(pennaNera.colore)
pennaNera.colore="Nero"
pennaRossa.colore="Rosso"
print(pennaRossa.colore)
print(pennaNera.colore)
'''

pennaRossa = pennarello('Rosso',"Penna Rossa")
pennaNera = pennarello("Nero","Penna nera")
#print(pennaRossa.colore , "-" ,pennaRossa.testo)
#print(pennaNera.colore,"-", pennaNera.testo)

print(pennaRossa.riepilogo())
print(pennaNera.riepilogo())


print(pennaRossa.controllaTestoLunghezza())
print(pennaNera.controllaTestoLunghezza())

pennaCeleste= pennarello("Celeste","Penna Celeste")
print(pennaCeleste.riepilogo())
print(pennaCeleste.controllaTestoLunghezza())

scatola= [pennaNera,pennaRossa,pennaCeleste]

for penna in scatola:
    print(penna.riepilogo(), penna.controllaTestoLunghezza())



pennaNera.lunghezza=21
for penna in scatola:
    #print(penna.riepilogo(), penna.controllaTestoLunghezza())
    print(penna)

print("-----------------")
print(pennaNera)
