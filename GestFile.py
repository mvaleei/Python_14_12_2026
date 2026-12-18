
filetesto= open("C:\\Disco_D\\Python_14_12_2026\\prova.txt","w")

print(type(filetesto))

'''
listaDati =[10,30,80,50]
print(type(listaDati))


anni=0
nome="Fabio"

print(type(anni))
print(type(nome))
maggiorenne = True   #true false
print(type(maggiorenne))


#print(nome + anni)


citta=["napoli","Milano","Roma"]
citta2= ["Como","Pescara","Bari"]
citta += citta2   #citta.append(citta2)
print(citta)
'''

#scriviamo nel file di testo creato all'inizio

filetesto.writelines("Sono la prima riga del file\n")
filetesto.writelines("Sono la seconda riga del file\n")
filetesto.writelines("Sono la terza riga del file")

filetesto.close()


#leggiamo il contentuto del file
fileletto= open("C:\\Disco_D\\Python_14_12_2026\\prova.txt","r") 

print(fileletto.readline())
fileletto.close()


#gestiamo un file csv
import csv  #built in


#consente di eseguire un blocco di codice, mediante la creazione di
#oggetti la cui vita, finisce quando si chiude il blocco
with open("C:\\Disco_D\\Python_14_12_2026\\FattureVirgola.csv","r") as readCSV  :
    print(type(readCSV))
    datiLetti = csv.reader(readCSV)
    print(type(datiLetti))
    for rigaLetta in datiLetti:
        print(rigaLetta)
        print(type(rigaLetta))

#print(readCSV)


        



