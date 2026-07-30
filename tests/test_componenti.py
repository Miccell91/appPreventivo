"""
test della funzione calcolo per 
valutare solo il risultato della addizione.

"""

from calcolo import calcolo_componenti

print ("file trovato")

def test_calcolo():
 quantità = 2
 prezzo = 5

 risultato = quantità * prezzo
 
 controllo = calcolo_componenti(quantità, prezzo)
 
 assert risultato == controllo, "Il risultato non è corretto"
 
 
 




