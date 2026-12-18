

#installare pyodbc
#pip install pyodbc


import pyodbc

#lista dei driver odbc intallati
print(pyodbc.drivers())

"""
#sql server
conn = pyodbc.connect('DRIVER={SQL Server};SERVER=LAPTOP-T7M4RP25\\SQLEXPRESS;DATABASE=TestServizi;UID=sa;PWD=Coletti1')
cursor = conn.cursor()

#lettura dati
cursor.execute('SELECT * FROM poi')
righe = cursor.fetchall()
#commentate per veder gl altri db
for riga in righe:
    #print(type(riga))
    #print(riga)
    print(riga.Descrizione)


#scrivo...

cursor.execute("insert into poi (descrizione,lat,long) values('python',55,66)")
conn.commit()


cursor.close()
conn.close()


#mysql
connmysql = pyodbc.connect("DRIVER={MySQL ODBC 5.3 Unicode Driver};SERVER=localhost;DATABASE=dbmio;USER=root;PASSWORD=Coletti1;")
cur_mysql=connmysql.cursor()

#leggo i dati
cur_mysql.execute('select * from films')
righe = cur_mysql.fetchall()
for riga in righe:
    #print(type(riga))
    #print(riga)
    print(riga.titolo)


#scrivo...
    
cur_mysql.execute("insert into films (titolo,trama,voto,id) values('python','python odbc film',5,10)")
connmysql.commit()


cur_mysql.close()
connmysql.close()


#ORACLE  -> RICORDARSI DI Avviare il servizio
#INSTALLARE DRIVER ODBC (VEDI FILE SCARICATO)

connOracle = pyodbc.connect("DRIVER={Oracle in OraDB21Home1};DBQ=localhost:1521/xe;UID=SYS;PWD=Coletti1 as SYSDBA;DBA Privilege=SYSDBA")
cur_Oracle=connOracle.cursor()

try:
    cur_Oracle.execute('select * from CLIENTI')
    righe = cur_Oracle.fetchall()
    #print(type(righe))
    for riga in righe:
        #print(type(riga))
        #print(riga)
        print(riga.NOME)

except Exception as errore:
    print(errore)



#postgres
#installare driver odbc


conn_str = (
    "DRIVER={PostgreSQL Unicode};"
    "DATABASE=Vigili;"
    "UID=postgres;"
    "PWD=Coletti1;"
    "SERVER=localhost;"
    "PORT=5432;"
    )

connPost = pyodbc.connect(conn_str)
cur_Post=connPost.cursor()

cur_Post.execute('SELECT * FROM public.persona')
righe = cur_Post.fetchall()
#print(type(righe))
for riga in righe:
    #print(type(riga))
    #print(riga)
    print(riga.nominativo)


"""
