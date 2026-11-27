import json



def carica_file(testo: str):
    """
Funzione carica_file: 
aggiunge gli elementi della lista salvati in formato json

"""
    with open(testo, 'r') as file:

       risultato = json.load(fp = file)

    if not isinstance(risultato,list):
        raise ValueError ("Struttura non valida")

    return risultato

  
       