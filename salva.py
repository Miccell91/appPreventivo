import json

"""
funzione salva_testo: prende in input i componenti inseriti
e salva in file formato JSON

"""

def salva_testo(componenti):
     with open('salvataggio.json', 'w') as file:
    
      json.dump(componenti, file)
    
      
