
"""
Bot Preventivo

Funzioni principali
-Funzione aggiungi componenti:
chiede in input il nome del componente, del prezzo con controllo del valore
ritorna i valori inseriti.

-Funzione stampa riepilogo
uso del ciclo for per ottenere il nome ed il prezzo dei componenti per poi sommarlo
alla fine stampa con formattazione il totale dei dati inseriti nome: prezzo:.

-Funzione main
creazione della list con inserimento input numero componenti con ciclo for per inserirli al suo
interno, controllo del input inserisci componenti di tipo intero.

"""
"Funzione che prende in input il componente e il prezzo"
def aggiungi_componente():
     nome_componente=input("Inserisci il componente: ")

     while True:
         try:
             prezzo=float(input("inserisci il prezzo: "))

             break
         except ValueError:
             print("Inserisci un valore valido")
     return {
         "nome_componente" : nome_componente,
         "prezzo": prezzo
     }
      
"Funzione per stampare a video il risultato dello scontrino con formattazione"
def stampa_riepilogo(componenti):
    risultato = 0

    print("\n--- RIEPILOGO COMPONENTI ---\n")

    for c in componenti:
        print(f"{c["nome_componente"].ljust(10)}  {c["prezzo"]}  EURO")
        risultato+=c["prezzo"]

    
    print("\n----------------------")
    return print(f" TOTALE: {risultato} EURO")
    
    
   
               
"Funzione crea lista con inserimento numero componenti e stampa a video il risultato finale"
def main():
    componenti=[]
    while True:
     try:
        inserisci_componenti=int(input("Quanti componenti vuoi inserire? "))
        break
     except ValueError:
         print("inserisci un valore corretto")

    for i in range(inserisci_componenti):
        componente= aggiungi_componente()
        componenti.append(componente)

    stampa_riepilogo(componenti)

    
        
    


if __name__=="__main__":
    main()


" git status"
        
        
       
        
   