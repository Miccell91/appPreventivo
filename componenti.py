
"""
Funzioni principali
-Funzione aggiungi componenti:
chiede in input il nome del componente, del prezzo e della quantità
ritorna i valori inseriti.

"""

def aggiungi_componente(nome_componente: str, quantità: int, prezzo: float):
     while True:
          try:

           if isinstance(quantità, int):
            break
           else:
            print ("Non è un valore intero!")
            break
          except ValueError:
           print ("errore")

     return {
         "nome_componente" : nome_componente,
         "quantità" : quantità,
         "prezzo": prezzo
     }



    