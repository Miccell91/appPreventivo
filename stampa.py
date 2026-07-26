
"""
-Funzione stampa riepilogo
uso del ciclo for per ottenere il nome ed il prezzo dei componenti per poi sommarlo
alla fine stampa con formattazione il totale dei dati inseriti nome: prezzo:.

"""


     
"Funzione per stampare a video il risultato dello scontrino con formattazione"
def stampa_riepilogo(componenti):
    risultato = 0
    calcolo_quantità = 0
    moltiplica_prezzo = 0

    print("\n--- RIEPILOGO COMPONENTI ---\n")

    for c in componenti:
        print(f"{c["nome_componente"].ljust(10)} {c["quantità"]} QUANTITA'  {c["prezzo"]}  EURO")
        
        risultato += c["quantità"] * c["prezzo"]

    
    print("\n----------------------")
    return print(f" TOTALE: {risultato} EURO")
    
    
   
               

    
        
    



        
       
        
   