from tkinter import ttk, messagebox

"""
Funzioni principali
-Funzione aggiungi componenti:
chiede in input il nome del componente, del prezzo e della quantità
ritorna i valori inseriti.

"""

def aggiungi_componente(nome_componente: str, quantità: int, prezzo: float):
     

  if isinstance(quantità, int):
     
     risultato = {
     "nome_componente" : nome_componente,
     "quantità" : quantità,
     "prezzo": prezzo
     }
     return risultato
  
  else:
    return "Quantità non valida"
   
    