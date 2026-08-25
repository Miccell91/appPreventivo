
from componenti import aggiungi_componente
from stampa import stampa_riepilogo
from elimina import elimina_componente
from salva import salva_testo
from carica import carica_file
import time
"""
BOT PREVENTIVO - Versione CLI

Descrizione:
Applicazione da riga di comando per la gestione di un preventivo.
Permette di inserire componenti con prezzo, visualizzare il riepilogo
e calcolare il totale complessivo.

Funzionalità:
- Inserimento componenti (nome + prezzo)
- Validazione input numeri  
- Visualizzazione preventivo completo
- Calcolo totale
- Elimina componenti nella lista
- Menu interattivo persistente
- Salvataggio componenti in file JSON

Struttura:
- main(): gestisce il flusso del programma
- aggiungi_componente(): input e validazione dati
- stampa_riepilogo(): output e calcolo totale
- elimina_componente(): input e output 
- salva_testo(): genera file JSON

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
   
   
   while True:
     
     print ("\n")
     print ("premi 1 per inserire il componente")
     print ("premi 2 per visualizzare il preventivo")
     print ("premi 3 per eliminare un elmento dalla lista")
     print ("premi 4 per uscire")
     
     try:
        scelta= int(input())
        if 1 <=  scelta  <= 4:
          if scelta == 1 :
           nome = input("Inserisci il componente: ")
           while True:
             try:
               quantità = int(input("Inserisci la quantità: "))
               if quantità > 0:
                 break
               else:
                 print ("La quantità deve essere maggiore di zero")
             except ValueError:
              print ("inserisci un valore valido")
               
           while True:
             try:
               prezzo= float(input("Inserici il prezzo: "))
               if prezzo > 0:
                 break
               else:
                 print("Inserisci un numero maggiore di zero")

             except ValueError:
              print ("inserisci un valore valido")     

           
           inserisci_componenti= aggiungi_componente(nome,quantità,prezzo)
           componenti.append(inserisci_componenti)
           
           
          elif scelta == 2:
           lista_componenti = carica_file()
           componenti.extend(lista_componenti)
           stampa_riepilogo(componenti)
          

          elif scelta == 3:
           elimina_componente(componenti)
           
          elif scelta == 4:
           salva_testo(componenti)
           
           programma_attivo = False
           break
        else:   
         print("valore non consentito")

     except  ValueError:
        print ("Errore")
      
    
     
 
if __name__=="__main__":
    main()


        
        
       
        
   