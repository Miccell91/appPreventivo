
from componenti import aggiungi_componente
from stampa import stampa_riepilogo
from elimina import elimina_componente
from salva import salva_testo
from carica import carica_file
from scegli_preventivo import scegli_preventivo
from leggi_preventivi import lista_preventivi
import time
from gui import avvia_gui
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
- Caricare file in JSON salvati nella cartella preventivi
- Salvataggio in chiusura, componenti in file JSON
- Uscita dal programma con controllo errori salvataggio 

Struttura:
- main(): gestisce il flusso del programma
- aggiungi_componente(): input e validazione dati
- stampa_riepilogo(): output e calcolo totale
- elimina_componente(): input e output 
- scegli preventivo(): carica i preventivi salvati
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
  avvia_gui(componenti)

  return
  
  programma_attivo = True
  while programma_attivo:
   
   
   while True:
     
     print ("\n")
     print ("premi 1 per inserire il componente")
     print ("premi 2 per visualizzare il preventivo")
     print ("premi 3 per eliminare un elmento dalla lista")
     print ("premi 4 per caricare i preventivi salvati")
     print ("premi 5 per uscire")
     
     try:
        scelta= int(input())
        if 1 <=  scelta  <= 5:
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
           
           stampa_riepilogo(componenti)
          

          elif scelta == 3:
           elimina_componente(componenti)

          elif scelta == 4:
            risultato = lista_preventivi()
            controllo = scegli_preventivo(risultato)
          
            if controllo is not None:
              componenti = controllo
            else:
               print("")
             
            
           
          elif scelta == 5:
           while True:
            domanda = input(" Vuoi salvare il preventivo? [s/n] ")
            if domanda == "s":
             salvataggio_corretto = salva_testo(componenti, "preventivi")
             if salvataggio_corretto:
               print ("Salvataggio completato!")
               programma_attivo = False
               return programma_attivo
             else:
               print("Errore durante il salvataggio!!, riprova..")
               
            elif domanda == "n":
             programma_attivo = False
             return programma_attivo
             

            else:
             print("valore non consentito")
         
        else:   
         print("valore non consentito")

     except  ValueError:
        print ("Errore")
      

if __name__=="__main__":
    main()


        
        
       
        
   