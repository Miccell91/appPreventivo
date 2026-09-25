from carica import carica_file

"""
Funzione scegli_preventivo: 
- controllo cartella preventivi da risultato della funzione 
  lista_preventivi, se presenti file json nel caso negativo restituisce errore.
- stampa file json con numerazione.
- controllo input indice corretto in caso di errore stampa numero non valido, per altri caratteri errore.
- ritorna funzione carica_file. 

"""

def scegli_preventivo(risultato):
    
    controllo_file = len(risultato)

    if controllo_file == 0:
        print ("Nessun file json presente")
        return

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
         
         
          


    