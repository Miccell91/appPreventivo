from carica import carica_file



def scegli_preventivo(risultato):
    """
Funzione scegli_preventivo: 
- riceve la lista dei file JSON ottenuta da lista_preventivi().
- controlla se sono presenti file JSON; in caso negativo stampa un messaggio.
- stampa i file JSON disponibili con numerazione.
- richiede all'utente l'indice del preventivo da caricare.
- verifica che l'indice sia compreso nell'intervallo disponibile.
- in caso di input non numerico gestisce ValueError.
- passa il file selezionato a carica_file().
- restituisce il preventivo caricato.

"""
    
    controllo_file = len(risultato)

    if controllo_file == 0:
        print ("Nessun file json presente")
        return

    else:
     indice = 0
     for c in risultato:
        indice += 1
        print (f"\n{indice}-{c}")

    print ("Quale preventivo vuoi caricare?")
    while True:
      try:
       indice_preventivo= len(risultato)
       selezione =int(input())
       if 1 <= selezione <= indice_preventivo:
          selezione -= 1 
          file = risultato[selezione]
         
         
          return  carica_file(file)
          
       else:
          print ("numero non valido")

      except ValueError:
         print ("Errore")
         
         
          


    