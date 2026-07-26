
"""
Funzioni principali
-Funzione aggiungi componenti:
chiede in input il nome del componente, del prezzo con controllo del valore
ritorna i valori inseriti.

"""
"Funzione che prende in input il componente e il prezzo"
def aggiungi_componente():
     nome_componente=input("Inserisci il componente: ")

     while True:
         try:
             quantità=int(input("inserisci la quantità: "))
             prezzo=float(input("inserisci il prezzo: "))

             break
         except ValueError:
             print("Inserisci un valore valido")
     return {
         "nome_componente" : nome_componente,
         "quantità" : quantità,
         "prezzo": prezzo
     }
      

    