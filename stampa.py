from calcolo import calcolo_componenti
import time

"""
-Funzione stampa riepilogo
uso del ciclo for per ottenere il nome, la quantità, il prezzo dei componenti.
Importata la funzione calcolo_componenti per moltiplicare la quantità per prezzo, successivamente sommata.
alla fine stampa con formattazione il totale dei dati inseriti nome: quantità: prezzo:.

"""


     
"Funzione per stampare a video il risultato dello scontrino con formattazione"
def stampa_riepilogo(componenti):
    
    calcolo_totale = 0
   
    print("\n--- RIEPILOGO COMPONENTI ---\n")

   

    for c in componenti:
        print(f"{c["nome_componente"].ljust(10)} {c["quantità"]}  QUANTITA'  {c["prezzo"]}  EURO")
        totale_componente = calcolo_componenti(c["quantità"], c["prezzo"])
        calcolo_totale += totale_componente 
        
    
    print("\n----------------------")
    return print(f" TOTALE: {calcolo_totale} EURO")
    
    
   
               

    
        
    



        
       
        
   