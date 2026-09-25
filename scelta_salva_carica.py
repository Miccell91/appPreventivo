from salva import salva_testo
from carica import carica_file


def scelta_salva_carica(componenti, testo):
   
    while True:  
     scelta = input("premi s per salvare o c per caricare: ")
    
     if scelta != "s" and scelta !=  "c" :
           print("valore non corretto")
           continue
                 
    
    
     if scelta == "s":
         salva_testo (componenti)
         print ("testo salvato")
         return componenti 
            
     elif scelta == "c":
        lista_componenti = carica_file(testo)
        print ("testo caricato")
        return lista_componenti

    
            

            
if __name__=="__main__":
    componenti = []
    testo = "json"
    scelta_salva_carica(componenti, testo)
