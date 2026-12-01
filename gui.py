import tkinter as tk
from tkinter import ttk, messagebox, filedialog
from componenti import aggiungi_componente
from calcolo import calcolo_totale_preventivo
from salva import salva_testo
from carica import carica_file
import json


def avvia_gui(componenti: list):
  
    #Impostazione finestra
    root = tk.Tk()
    root.title("AppPreventivo")
    root.geometry("840x380")
    root.minsize(400, 300)


    # Funzioni
    
    def gestisci_inserimento():
        '''
            GESTISCI INSERIMENTO
            Descrizione:
        
            Gestisce l'inserimento di nuovi componenti nel preventivo attraverso i campi di input dell'interfaccia grafica.
            Raccoglie i dati relativi al nome del componente, alla quantità e al prezzo unitario.
            Aggiorna la lista dei componenti e la visualizzazione del preventivo.
        
            Funzionalità:
        
            Acquisisce i valori inseriti dall'utente nei campi di input.
            Esegue un controllo sulla validità dei dati, verificando che quantità e prezzo siano convertibili nei rispettivi tipi numerici.
            In caso di valori non validi, interrompe l'inserimento e visualizza un messaggio di errore.
            Richiama la funzione aggiungi_componente() per generare il dizionario contenente i dati del componente.
            Verifica che il risultato restituito sia valido prima di aggiungerlo alla lista componenti[].
            Richiama la funzione calcolo_totale_preventivo() per aggiornare il totale del preventivo.Inserisce i dati nella tabella e aggiorna il valore complessivo visualizzato.
            Svuota automaticamente i campi di input dopo un inserimento completato correttamente.
        
            Struttura:
            Acquisizione dei dati dai campi di input tramite le variabili associate all'interfaccia grafica.
            Blocco try/except per la gestione degli errori di conversione dei valori numerici.
            Chiamata alla funzione aggiungi_componente() per la creazione del dizionario.
            Controllo del tipo di dato restituito tramite isinstance().
            Aggiornamento della lista componenti[] e calcolo del totale tramite calcolo_totale_preventivo().
            Aggiornamento degli elementi grafici della tabella e dei campi di input.
        
            '''
        nome_componente = cattura_nome_componente.get()
        try:
         quantità = int(cattura_quantità.get())
         if not quantità > 0:
            raise ValueError("La quantità deve essere maggiore di zero")
         prezzo = float(cattura_prezzo.get())
         if not prezzo >= 0:
           raise ValueError("Il prezzo deve essere 0 o maggiore")
        
        except ValueError as a:
         messagebox.showinfo(title="Errore",message=f"{a}")
         return
 
        inserimento = aggiungi_componente(nome_componente,quantità,prezzo)
        if isinstance(inserimento, dict):

         componenti.append(inserimento)
         preventivo.set(f"{calcolo_totale_preventivo(componenti) } Euro")
         
         print(f"{componenti}")

         cattura_nome_componente.delete(0,tk.END)
         cattura_quantità.delete(0,tk.END)
         cattura_prezzo.delete(0,tk.END)    
        
         tabella.insert("","end",values=(inserimento["nome_componente"],inserimento["quantità"],f"{inserimento["prezzo"]} EURO"))
          
        else:
         messagebox.showinfo(title="Errore",message= inserimento)

    def gestisci_eliminazione():
      '''
          GESTISCI ELIMINAZIONE
      
          Descrizione:
      
          Gestisce la selezione della riga con messaggio di errore nel caso si prema il tasto elimina riga prima di averla
          selezionata. Recupero della tupla, e eliminazione della riga nella Treeview e eliminazione nella lista componenti.
          Aggiornamento della tabella 
      
          Funzionalità:
      
          Acquiscisce l'interazione dalla riga nella tabella selezionata,
          controllo validità della selezione, estazione della variabile iid per ricavare l'indice della riga nella Treeview,
          eliminazione dalla lista componenti e riga nella tabella, e relativo aggiornamento del risultato con la funzione
          calcolo_totale_preventivo(componenti) e aggiornamento della variabile grafica con preventivo.set()
      
          Struttura:
      
          Acquisizione dalla interfaccia grafica, controlli con relativa finsetra di avviso.
          Creazione di variabile iid contenente l'indice della tupla, passato alla variabile indice per assocciarne 
          il corrispettivo, eliminazione dalla lista componenti[] e tabella.delete() nella Treeview. Aggiornamento del totale
          con la variabile preventivo.set() con passaggio calcolo_totale_preventivo()
          
          '''
      selezione = tabella.selection()

      if not selezione:
        messagebox.showinfo(
          title="Attenzione",
          message=" Seleziona un componente da eliminare."
        )
        return

      iid = selezione[0]
      indice = tabella.index(iid)
      componenti.pop(indice)
      tabella.delete(iid)
      preventivo.set(f"{calcolo_totale_preventivo(componenti) } Euro")

    def gestisci_salvataggio():
      """
          DESCRIZIONE:
          Funzione che gestisce il salvataggio attraverso la funzione salva_testo(), restituisce messaggi di errore
          in base al esito booleano.
      
          """
      controllo =salva_testo(componenti,"preventivi")
      if not controllo:
       messagebox.showerror(title="Errore",message="Errore nel salvataggio")
      else:
        messagebox.showinfo(title="Salvataggio",message="Salvataggio completato")

    def gestisci_caricamento():
     """
     Descrizione: 
     Gestione del controllo file tramite chiamata della finestra filename,
     filtro attivo per soli file json. Attraverso le funzioni carica_file, gestisci_validazione_dati,
     esegue il controllo e verifica del file aperto, esito positivo aggiunge alla variabile componenti 
     gli elementi e aggiorna la tabella nella Treeview. Presenza di controlli JSONDecodError e ValueError.
     
     Funzioni:
     - carica_file()
     - gestisci_validazione_dati()
     - calcolo_totale_preventivo()

     """
       
     try:
      controllo_file = filedialog.askopenfilename(filetypes= [("File JSON", "*.json")])
      if not controllo_file.endswith(".json"):
         raise ValueError("File errato")
      
      risultato = carica_file(controllo_file)
      gestisci_validazione_dati(risultato)

      componenti.extend(risultato)
      for componente in risultato:
        tabella.insert(
          "","end",
          values= (componente["nome_componente"],componente["quantità"],f"{componente["prezzo"]} EURO"))
          
      preventivo.set(f"{calcolo_totale_preventivo(componenti) } Euro")
                    
     except json.JSONDecodeError as e:
      messagebox.showerror(title="Errore",message=f"Errore durante la lettura {e}")
     except ValueError as a:
      messagebox.showerror(title="Errore",message= f"{a}")

    def gestisci_validazione_dati(risultato):
      """
      Descrizione:
      Funzione che controlla la validazione dei dati presenti nel file. 
      - Controllo se è un dizionario.
      - Controllo se tutte le chiavi sono presenti (nome_componente, quantità, prezzo).
      - Controllo dei tipi se corrispondono ai valori assegnati.

      """
      sequenza_chiavi = ("nome_componente","quantità","prezzo")
       
      for i in risultato:
          if not isinstance(i,dict):
           raise ValueError("L'elemento non è un dizionario")
          
     
          for chiave in sequenza_chiavi:
            if chiave not in i:
             raise ValueError(f"Chiave obbligatoria mancante:{chiave}")
                  
          if not isinstance(i["nome_componente"],str):
             raise ValueError("Il nome del componente non è una stringa")
                  
          if not isinstance(i["quantità"],int) or isinstance(i["quantità"],bool):
             raise ValueError("La quantità non è un numero intero")
          
          if not i["quantità"] > 0:
             raise ValueError("La quantità deve essere maggiore di zero")
                  
          if  isinstance(i["prezzo"],bool) or not isinstance (i["prezzo"],(int,float)):
             raise ValueError("Il prezzo non è un numero intero/float") 

          if not i["prezzo"] >= 0:
            raise ValueError("il prezzo non può essere negativo")
           
     
    # Impostazione Widget inserimento componenti
    inserimento_componente = ttk.Frame(root)
    inserimento_componente.pack()

    ttk.Label(inserimento_componente, text= "INSERIMENTO COMPONENTE").grid(column=3, row=0)

    ttk.Label(inserimento_componente,text="Nome componente:").grid(column=0,row=1,padx=(5,5))
    cattura_nome_componente = ttk.Entry(inserimento_componente)
    cattura_nome_componente.grid(column=1,row=1)

    ttk.Label(inserimento_componente, text="Quantità:").grid(column=2,row=1,padx=(20,1))
    cattura_quantità =ttk.Entry(inserimento_componente)
    cattura_quantità.grid(column=3,row=1)

    ttk.Label(inserimento_componente,text="Prezzo:").grid(column=4,row=1,padx=(5,5))
    cattura_prezzo = ttk.Entry(inserimento_componente)
    cattura_prezzo.grid(column=5, row=1)

    # Bottone di validazione nelle Label componente, quantità, prezzo da funzione gestisci_inserimento
    bottone_inserimento = ttk.Button(inserimento_componente,text="INSERISCI",command= gestisci_inserimento)
    bottone_inserimento.grid(column=6, row=1,padx=(10,5))

    
    # Intestazione Widget tabella
    inserisci_tabella = ttk.Frame(root)
    inserisci_tabella.pack()

    ttk.Label(inserisci_tabella,text="ELENCO COMPONENTI").grid(column=2, row=0)
    tabella = ttk.Treeview(inserisci_tabella, columns= ("Componente","Quantità","Prezzo"), show="headings")
    tabella.grid(column=1,row=1,columnspan=3)

    tabella.heading("Componente",text="Componente",anchor= 'w')
    tabella.heading("Quantità",text="Quantità",anchor= 'w')
    tabella.heading("Prezzo",text="Prezzo",anchor= 'w')

    tabella.column("Componente",anchor='center')
    tabella.column("Quantità",anchor='center')
    tabella.column("Prezzo",anchor='center')

    # Riepilogo
    riepilogo = ttk.Frame(root)
    riepilogo.pack()

    # Variabile mostra il totale dei componenti inseriti, preventivo viene aggiornato nella def gestisci_inserimento
    preventivo = tk.StringVar(riepilogo,calcolo_totale_preventivo(componenti))
    
    totale_preventivo= ttk.Label(riepilogo,textvariable = preventivo)
    totale_preventivo.grid(column=2, row=1)
    ttk.Label(riepilogo,text="Totale preventivo").grid(column=1, row=1)

    # Bottone elimina la riga selezionata tramite la funzione gestisci_eliminazione
    bottone_cancella = ttk.Button(riepilogo, text="ELIMINA RIGA",command= gestisci_eliminazione)
    bottone_cancella.grid(column=2, row=2, sticky='se')

    # Bottone salvataggio preventivi
    bottone_salvataggio = ttk.Button(riepilogo,text="SALVATAGGIO",command= gestisci_salvataggio)
    bottone_salvataggio.grid(column=2,row=3, sticky='se')

    # Bottone carica preventivi
    bottone_carica = ttk.Button(riepilogo,text="CARICA",command=gestisci_caricamento)
    bottone_carica.grid(column=2,row=4,sticky='se')

    root.mainloop()



 