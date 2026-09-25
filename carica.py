import json

"""
Funzione carica_file: 
aggiunge gli elementi della lista salvati in formato json

"""

def carica_file(testo):
    with open(testo, 'r') as file:

       risultato = json.load(fp = file)

       
       return risultato
       