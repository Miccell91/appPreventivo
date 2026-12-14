# AppPreventivo

AppPreventivo è un applicazione desktop sviluppata in Python per la gestione e il calcolo di preventivi

Il programma permette di inserire componenti specificando nome, quantità e prezzo unitario,
calcolare automaticamente il totale e gestire l'archiviazione dei preventivi attraverso file in formato JSON.

L'applicaizone utilizza un'interfaccia grafica realizzata con Tkinter e organizza le principali funzionalità in moduli Python separati.

## Funzionalità Principali
- Inserimento di componenti tramite interfaccia grafica.
- Indicazione della quantità e del prezzo unitario.
- Calcolo automatico del totale del preventivo.
- Visualizzazione dei componenti inseriti tramite tabella.
- Eliminazione di un componente selezionato.
- Salvataggio dei preventivi in formato JSON.
- Caricamento di preventivi precedentemente salvati.
- Controllo e validazione dei dati durante il caricamento.

 ## Tecnologie utilizzate
 - **Python 3.13**: linguaggio di programmazione utilizzato per lo sviluppo dell'applicazione.
 - **Tkinter**: libreria utilizzata per la realizzazione dell'interfaccia grafica.
 - **JSON**: formato utilizzato per la memorizzazione e il caricamento dei preventivi.
 - **Moduli standard Python**: *os* per la gestione delle cartelle e dei percorsi,*datetime* per la generazione dei nomi dei file
 e *json* per la gestione dei dati. 

 ## Struttura del progetto

preventivi.

tests.

calcolo.py.

carica.py.

componenti.py.

elimina.py.

gui.py.

leggi_preventivi.py.

main.py.

README.md.

salva.py.

salvataggio.json.

scegli_preventivo.py.

stampa.py.


## Requisiti

Per utilizzare AppPreventivo sono necessari:
- Python 3.13 o versione compatibile.
- Tkinter, incluso normalmente nelle distribuzioni standard di Python.

## Gestione dei dati

I preventivi vengono salvati in formato JSON all'interno della cartella preventivi.

Ogni file viene identificato attraverso una data e un orario di creazione, utilizzati per generare il nome del file.

Durante il caricamento, l'applicazione verifica la struttura dei dati e controlla la presenza delle informazioni necessarie per ogni
componenti:
 - *nome_componente*
 - *quantità*
 - *prezzo*

 I dati vengono convertiti in oggetti Python e utilizzati per aggiornare la tabella e ricalcolare il totale del preventivo.

 ## Diagramma di flusso
 ```mermaid
 flowchart TD
    %% Nodes
        A[Avvio applicazione] --> B[main.py]
        B --> C[avvia_gui] 
        C --> D[Finestra Tkinter] --> E["root.mainloop()"]
        E --> F{Operazione richiesta dall'utente}
        F --> G[Inserimento componente]
        G --> G1{Dati validi?}
        G1 --> |SI| G2[Creazione componente]
        G2 --> G5[Aggiornamento lista componenti] --> G6[Aggiornamento tabella Tkinter] --> G7[Ricalcolo totale] --> Z[Nuova attesa eventi]
        G1 --> |NO| G3[Messaggio di errore]
        F --> H[Eliminazione componente]
        H --> H1{E'stato selezionato un componente}
        H1 --> |SI| H2[Il programma individua il componente da eliminare]
        H1 --> |NO| H3[Viene mostrato un messaggio d'info e termina l'operazione]
        H2 --> H4[Eliminazione dalla lista componenti] --> H5[Eliminazione della tabella Tkinter] -->H6[Ricalcolo del totale] --> Z[Nuova attesa eventi]
        F --> I[Salvataggio preventivo]
        I --> I1[Utente preme salva] --> I2["Viene richiamata salva_testo()"] --> I3[Il programma verifica l'esito del salvataggio] --> I4[Creazione file JSON] --> I5{Salvataggio riuscito?}
        I5 --> |SI| I6[Messaggio di conferma] --> Z[Nuova attesa eventi]
        I5 --> |NO| I7[Messaggio di errore]
        F --> L[Caricamento preventivo]
        L --> L1[Utente preme carica] --> L2[Apertura finestra di selezione JSON]
        L2 --> L3{File selezionato?}
        L3 --> |SI| L4["Lettura tramite carica_file()"]
        L4 --> L6["Validazione dei dati tramite gestisci_validazione_dati()"]
        L6 --> L7{Dati validi?}
        L7 --> |SI| L8[Aggiornamento lista e tabella] --> L9[Ricalcolo del totale] --> Z[Nuova attesa eventi]
        L7 --> |NO| L10[ Messaggio d'errore]
        L3 --> |NO| L5[Messaggio d'errore]
 ```