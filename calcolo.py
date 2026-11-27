

def calcolo_componenti(quantità: int, prezzo: float) -> float:
 """
funzione calcola componenti
input di due variabili quantità e prezzo in output il risultato
della moltiplicazione
"""

 risultato = quantità * prezzo

 return risultato


def calcolo_totale_preventivo(componenti):
 totale = 0

 for componente in componenti:
  quantità = componente["quantità"]
  prezzo = componente["prezzo"]
  
  totale_intermedio = calcolo_componenti(quantità, prezzo)
  totale += totale_intermedio

 return totale
 


