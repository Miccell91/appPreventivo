import json
from datetime import datetime
import os

"""
funzione salva_testo: prende in input i componenti inseriti
e salva in file formato JSON, nomina il file con formato data-ora.
Controllo cartella preventivi è presente.
Creazione della cartella in caso di esito negativo.
Controllo errori in fase di salvataggio.

"""

def salva_testo(componenti: list, nome_catella: str):
     data_ora = datetime.now()
     nome_file = data_ora.strftime("%Y-%m-%d_%H-%M-%S")

     
     try:
       if os.path.exists(f"{nome_catella}"):
          print ("cartella presente")         
                 
       else:
        print ("cartella non presente")
        os.makedirs(f"{nome_catella}", exist_ok= False)
        print ("cartella creata")

       with open(f'{nome_catella}/{nome_file}.json', 'w') as file:
         json.dump(componenti, file)
         print ("Il file è stato salvato")
                  
         return True
       
     except OSError:
         print ("Errore nel salvataggio")
         return False




      
