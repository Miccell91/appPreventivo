



def elimina_componente(componenti):
    """
-Funzione elimina componente:
controllo se sono presenti elementi nella lista
esito negativo ritorno messaggio lista vuota
esito positivo stampa messaggio di scelta eliminazione del componente.

"""
    componenti_presenti=len(componenti)
    
    if componenti_presenti == 0 :
        print("Nessun componente inserito")
        return
           
    
    indice=0
    for c in componenti:
        indice += 1 
        print(f"\n{indice}-{c}")
            
        

    print("Quale componente vuoi eliminare?")
    while True:
       
     try:
        numera_componenti= len(componenti)
        selezione=int(input())
        if 1 <= selezione <= numera_componenti:
         del componenti[selezione-1]
         print(f"{componenti}")
         break
        else:
         print("numero non valido")
    
     except ValueError:
        print ("Errore")
        
    


    

            

            
