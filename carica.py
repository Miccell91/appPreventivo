import json

def carica_file():
    with open('salvataggio.json', 'r') as file:

       risultato = json.load(fp = file)

       return risultato
       