"""
test per valutare l'inserimento dei componenti
nella funzione aggiungi_componente.

"""

from componenti import aggiungi_componente

def test_aggiungi_componente():
    
    atteso = {"nome_componente" : "SSD", 
                   "quantità" : 2,
                     "prezzo" : 2}
    atteso_2 ={"nome_componente" : "RAM", 
                   "quantità" : 2,
                     "prezzo" : 100.0}
    atteso_3 = {"nome_componente" : "CPU", 
                   "quantità" : 4.5,
                     "prezzo" : 25.50}
    

    risultato = aggiungi_componente("SSD", 2, 2 )
    risultato_2 = aggiungi_componente ("RAM", 2, 100.0)
    risultato_3 = aggiungi_componente ("CPU", 4.5, 25.50)
   
    
     
    assert atteso == risultato, "il risultato non è corretto"
    assert atteso_2 == risultato_2, "il risultato non è corretto"
    assert atteso_3 == risultato_3, " il risulato non è corretto"
    
    

