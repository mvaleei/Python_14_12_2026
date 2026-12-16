

#creiamo la classe
class pennarello:
    colore="grigio"
    testo="Pen start"
    __lunghezza=12


    #costruttore
    def __init__(self, coloreRicevuto,testoRicevuto):
        self.colore=coloreRicevuto
        self.testo=testoRicevuto

    def riepilogo(self):
        return self.colore + "-" + self.testo + "-" + str(self.__lunghezza)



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


print("----------dettagli scatola-----------")
pennaNera.lunghezzaMia=21
print(pennaNera.lunghezzaMia)
pennaRossa.lunghezzaMia=56
print(pennaRossa.lunghezzaMia)
for penna in scatola:
    print(penna.riepilogo(), penna.controllaTestoLunghezza())
    print(penna)

print("-----------------")
print(pennaNera)




print("----------gestione ereditarietà----------")
class appartamento:
    mq=0
    citta=""
    indirizzo= ""

    def __init__(self,mqRicevuti,cittaRicevuta,indirizzoRicevuto):
        self.mq=mqRicevuti
        self.citta=cittaRicevuta
        self.indirizzo=indirizzoRicevuto


    def riepilogo(self):
        return self.citta +"-"+self.indirizzo +"-"+ str(self.mq)
        


flaminio = appartamento(80,"Roma","Via Flaminia, 5")
print(flaminio.riepilogo())



class villa(appartamento):
    #citta=""
    #indirizzo=""
    #mq=0
    trattativa=""

    def __init__(self,trattativa,citta,mq,indirizzo):
        super().__init__(mq,citta,indirizzo)#costruttore della classe padre
        self.trattativa=trattativa

    def totaleVilla(self):
        return self.riepilogo() + "-" + self.trattativa
        



eur= villa("Privata","Roma",240,"Viale Europa, 55")
print(eur.riepilogo())
print(eur.totaleVilla())
