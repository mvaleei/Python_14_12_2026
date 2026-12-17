#pip install requests



#importiamo il moudlo per chiamare il web
import requests

#fissiamo l'url da contattare
api_url="https://jsonplaceholder.typicode.com/users"

#effettuiamo la chiamata al servizio (consumiamo il servizio)
risposta = requests.get(api_url)

#print(risposta)


#deserializzo la risposta
datiDeserializzati = risposta.json()

#print(datiDeserializzati)

for dato in datiDeserializzati:
    #print(dato)
    #print(type(dato))
    print(dato['username'],"-",dato['email'],"-",dato['address']['geo']['lat'])


#chiamata POST (invio di un nuovo oggetto che "dovrebbe" essere inserito nel db



nuovoUtente = {"id":999,"username":"Prova user","name":"Nome mio","email":"email@email.it"}

risposta = requests.post(api_url,json=nuovoUtente)

print(risposta.json())

print("Fine programma")
