

try:    #inserisco il codice che "potrebbe" dare errori
    #anni =input("Quanti anni hai")
    #[calcolo = anni/4
    #calcolo =int(anni)/0

    #print(citta)
    nome="Fabio"


except ZeroDivisionError:
    print("Attenzione, non puoi dividere per 0")

except TypeError:
    print("Attenzione. Errore di conversione dei dati")

except NameError:
    print("Attenzione variabile inesistente")


except:
    print("Attenzione c'è un errore")


finally:  #non'è obbligatorio, ma viene eseguito sia in presenza che in assenza di errore
    print("Codice eseguito a prescindere da un eventuale errore")    
