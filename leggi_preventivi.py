import os



def lista_preventivi():
 """
Funzione lista_preventivi:
legge dalla cartella preventivi i file con estensione .json
e restituisce i file trovati.

"""
 lista = os.listdir("preventivi")
 risultato = []
 
 for c in lista:
  
  if  c.endswith(".json"):
   risultato.append(os.path.join("preventivi",c))

 return risultato 


 
  
