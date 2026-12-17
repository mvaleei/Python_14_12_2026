


import requests


api_url = "https://jsonplaceholder.typicode.com/users"
api_url_post = "https://jsonplaceholder.typicode.com/posts"


def chiamata(url):
    risposta= requests.get(url)
    return risposta.json()
    

#risposta = requests.get(api_url)


datiUtenti= chiamata(api_url) # risposta.json()

for utente in datiUtenti:
    print(utente['id'] , "-" , utente['name'] ,utente['email'] )

scelta = input("Di quale utente vuoi vedere i posts")

#postLetti = requests.get(api_url_post)


datiPost = chiamata(api_url_post)  # postLetti.json()


for p in datiPost:
    if p["userId"] == int(scelta):
        print(p["id"],"-",p["title"], "-", p["body"])
