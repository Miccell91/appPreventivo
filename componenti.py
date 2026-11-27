from tkinter import ttk, messagebox



def aggiungi_componente(nome_componente: str, quantità: int, prezzo: float):
  """
Funzioni principali
-Funzione aggiungi componenti:
chiede in input il nome del componente, del prezzo e della quantità
ritorna i valori inseriti.

"""   

  if isinstance(quantità, int):
     
     risultato = {
     "nome_componente" : nome_componente,
     "quantità" : quantità,
     "prezzo": prezzo
     }
     return risultato
  
  else:
    return "Quantità non valida"
   
    