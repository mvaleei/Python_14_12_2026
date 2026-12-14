


importo= int(input("Importo della fattura."))
tipo = int(input("Tipologia prodotto."))
fatturabile= input("Fatturabile: S/N.")

if tipo == 1:
    iva=5
    descrizione="Alimentari"
elif tipo == 2:
    iva= 10
    descrizione="Edilizia"
elif tipo == 3:
    iva= 2
    descrizione="Computer"
else:
    iva=45
    descrizione="Lusso"

saldo = importo
if fatturabile=="S":
    saldo = importo + importo*iva/100

fattura =""
if fatturabile != "S":
    fattura="non"

print("Il prodotto di tipo:", descrizione, ", con un importo di:", importo,  "ed ", fattura, "essendo fatturabile il saldo della fattura è:" , saldo)
