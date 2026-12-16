


def checkBox(boxDesiderato,listaCani,listaDiRitorno):
    #listaDiRitorno=[]
    
    for cane in listaCani:
        if cane[2] == boxDesiderato:
            listaDiRitorno.append(cane)
    #return listaDiRitorno
   
    
    


archivio=[]



#input
altri="s"
while altri =="s":
    
    nome=input("Nome del cane")

    corretta = True
    while corretta:  # corretta == True     |   !corretta  (corretta == False)
        razza=input("Razza del cane")
        aggr=0

        if razza == "Barboncino":
            aggr=2
            corretta = False
        elif razza == "Bassotto":
            aggr=4
            corretta = False
        elif razza == "Lupo":
            aggr=1
            corretta = False
        elif razza == "Golden":
            aggr=3
            corretta = False


    boxCorretto = True
    while boxCorretto:
        box = input("Box di inserimento")
        '''
        numeroCani=0
        for dog in archivio:
            if dog[2]==box:
                #numeroCani =numeroCani + 1
                numeroCani +=1  #/=  -= *=
                #numeroCani++  #numerocani--
        '''

        listaNuova=[]
        #print(len(listaNuova))
        checkBox(box ,archivio,listaNuova)
        numeroCani =len(listaNuova)
        if numeroCani <2:    
            #archivio.append(nome + ":" + razza + ":" + box)    
            archivio.append([nome,razza,box,aggr])
            boxCorretto = False
            #archivio.append({"nome":nome,"razza":razza,"box":box})
        else:
            print("Attenzione box saturo")

    altri=input("hai altri cani da inserire?")

#print(archivio)
#for dog in archivio:
#    print(dog)

#elaborazione
print("Hai inserito:", len(archivio), "cani")


#output
boxScelto =input("Di quale box vuoi la lista dei cani?")


listaFiltrata =[]
checkBox(boxScelto,archivio,listaFiltrata)

for cane in listaFiltrata:
    print(cane[0],"-",cane[1],"-",cane[3])


'''
for cane in archivio:
    #print("Massimo")
    if cane[2] == boxScelto:
        print(cane[0],"-",cane[1],"-",cane[3])
'''     
    
