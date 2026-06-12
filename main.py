
from componenti import aggiungi_componente
from stampa import stampa_riepilogo


    
   
               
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
        
        
       
        
   