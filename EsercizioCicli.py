

numeroFaldoni=0

totaleFatture =0  

altre="s"
while altre == "s":
    numeroFaldoni=numeroFaldoni +1
    numero =int(input("Numero di fatture da inserire nel blocco:"))

    fattureRange=range(1,numero+1)


    for numeroFattura in fattureRange:
        importo= int(input("Importo della fattura n" + str(numeroFattura) + ":"))
        totaleFatture = importo +totaleFatture

    print("Il saldo parziale dei blocchi è:", totaleFatture)

    altre=input("Hai un altro blocco da inserire")


print("Il numero dei blocchi inseriti è:",numeroFaldoni)
print("Il totale degli importi di tutti i blocchi inseriti è:", totaleFatture)
