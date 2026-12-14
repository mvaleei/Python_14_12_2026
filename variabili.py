
#riga di commento unica

'''

più righe
di commento

'''


citta = "Napoli"

print(citta)

print("La città di nascita è: " + citta)

anni=42
print(anni)

tipologia =True
print(tipologia)



print("Gli anni dichiarati sono: " + str(anni))   #conversione esplicita
print("Gli anni dichiarati sono:" , anni)  #conversione implicita

print("Sei maggiorenne? " + str(tipologia))   #conversione esplicita
print("Sei maggiorenne?" ,tipologia)   #conversione implicita


anniTest ="25"
print(anni + int(anniTest))


nuovaVariabile = citta,anni  # non posso utilizzare le conversioni implicite
print(nuovaVariabile)


calcoli =anni+ 10
print(calcoli)

calcoli =anni - 10
print(calcoli)
calcoli=anni/10
print(calcoli)
calcoli = anni * 10
print(calcoli)

print("Il valore attuale della variabile calcoli è:", calcoli)

anni=3
print("Il valore è:" *anni)

cognome= input("Qual'è il tuo cognome:")
print("Il tuo cognome è",cognome)

nuoviAnni =input("Quanti anni hai di servizio")   #restituiscono SEMPRE stringhe
anniDellaPersona= 20+int(nuoviAnni)
print(anniDellaPersona)

cittaNascita="Roma"
cittaLavoro=cittaNascita
print(cittaLavoro,cittaNascita)

cittaLavoro="cittaNascita"   #errore da non fare MAI
print(cittaLavoro,cittaNascita)

print("Sei nato nella città di:", citta, "ed hai anni:", anni, "e sei:", tipologia)

print('Messaggio per l"utente - fine del programma')
