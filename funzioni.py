

#funzione sintassi

'''
def nomefunzione():
    #saranno il codice hce verrà eseguito quando si richiamerà la funzione
    ---
    ----
    ----
'''  
#funzione basica
def semplice():
    print("Sono la funzione più semplice")
    print("Vengo richiamata e già so cosa fare")
    print("Finalmente verrò chiamata")


#chiamo la funzione semplice
semplice()
semplice()


print("----------funzione con parametro-------------")
def funzionaParametrica(anni,cognome):      #funzione con firma
    print("Il cognome ricevuto è:",cognome)
    if anni>17:
        print("Sei maggiorenne")
    else:
        print("Sei ancora piccolo ,attendi la maggiore età per la patente")
    semplice()

        
#chiamo la funzione con parametri
funzionaParametrica(15,"Gialli")
funzionaParametrica(48,"Gardini")


print("----------funzione con ritorno--------")
def funzioneConRitorno():
    print("Mi trovo nel blocco della funzione con ritorno")
    return "valore di ritorno"

variabile1= funzioneConRitorno()
variabile2= funzioneConRitorno()
print(variabile1,"-",variabile2)


print("--------funzione globale--------")
def globale(anniRicevuti):      #funzione con firma
    if anniRicevuti >17:
        return "Maggiorenne"
    else:
        return "Minorenne"

mario =globale(37)
carla= globale(17)
print(mario, "-",carla)



print("---------funzione con MULTI ritorno-----------")
def multi():
    print("Funzione multi ritorno")
    return 100,"Ciao",True  #ritorno sempre una tupla. per evitare lavarazione dei dati tornati dalla funzione


multiValori= multi()

print(multiValori)
