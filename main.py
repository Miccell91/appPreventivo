
from componenti import aggiungi_componente
from stampa import stampa_riepilogo

"""
BOT PREVENTIVO - Versione CLI

Descrizione:
Applicazione da riga di comando per la gestione di un preventivo.
Permette di inserire componenti con prezzo, visualizzare il riepilogo
e calcolare il totale complessivo.

Funzionalità:
- Inserimento componenti (nome + prezzo)
- Validazione input numerico
- Visualizzazione preventivo completo
- Calcolo totale
- Menu interattivo persistente

Struttura:
- main(): gestisce il flusso del programma
- aggiungi_componente(): input e validazione dati
- stampa_riepilogo(): output e calcolo totale

Note tecniche:
- Input protetto da ValueError
- Ciclo principale gestito da flag booleano (programma_attivo)
- Interazione completamente CLI (no GUI)

Autore: Mirco
Versione: 1.0
""" 
               

def main():
  componenti=[]
  programma_attivo = True
  while programma_attivo:
   print ("premi 1 per inserire il componente")
   print ("premi 2 per visualizzare il preventivo")
   print ("premi 3 per uscire")
   while True:
     try:
        scelta= int(input())
        if 1 <=  scelta  <= 3:
          if scelta == 1 :

           inserisci_componenti= aggiungi_componente()
           componenti.append(inserisci_componenti)
           
          elif scelta == 2:
        
           stampa_riepilogo(componenti)

          elif scelta == 3:
         
           programma_attivo = False
           return programma_attivo
        else:   
         print("valore non consentito")

     except  ValueError:
        print ("Errore")
      
    
     
 
if __name__=="__main__":
    main()


        
        
       
        
   