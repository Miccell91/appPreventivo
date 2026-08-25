import os

def lista_preventivi():
 lista = os.listdir("preventivi")
 risultato = []
 
 for c in lista:
  
  if  c.endswith("json"):
   risultato.append(c)

 return risultato 


  
  
