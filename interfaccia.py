import tkinter as tk
from tkinter import ttk, messagebox

# Creazione finestra
root = tk.Tk()
root.title("BotPreventivo")
root.geometry("640x480")
root.minsize (400, 300)

#-----------------------------------------------------------
# Funzioni 
def cattura_componente():
   converti = float(cattura.get())
   
   return converti

def controllo_bottone():
 try:
  if cattura_componente() > 0:
   print ("corretto")
  else:
   print("non corretto")
 except ValueError:
  print ("errore")

def leggi_selezione_corrente():
 riga= tabella.selection()
 print(f"{riga}")
 return riga

def elimina_dati():
 cancella = leggi_selezione_corrente()
 if cancella:
  tabella.delete(*cancella)
 else:
  print("non valido")

def aggiorna_riepilogo():
 numero_max= tabella.get_children()
 converti_quantità = 0
 somma_riga = 0
 totale_riga = 0
 somma_quantità =0
   
 for i in numero_max:
   recupero_valori = tabella.item(i, "values")
   nome, quantità, prezzo = recupero_valori
   converti_quantità = int(quantità)
   converti_prezzo = float(prezzo)

 # moltiplica il numero di componenti per il prezzo
   somma_riga = converti_quantità * converti_prezzo
 # somma i componenti moltiplicati per il prezzo per fornire il totale
   totale_riga += somma_riga
 # somma il numero dei componenti
   somma_quantità += converti_quantità

 totale_preventivo.set(f"Totale preventivo: {totale_riga} EURO")
 quantità_totale.set(f"Totale elementi: {somma_quantità}")
 
  
#-------------------------------------------------------------------------------------
# Widget riga cattura valore e restituisce il valore con messaggio a schermo
inserisci_componente = ttk.Frame(root)
inserisci_componente.pack()
ttk.Label(inserisci_componente, text="Prezzo componente: ").grid(column=0, row=0)

cattura = ttk.Entry(inserisci_componente)
cattura.grid(column= 1 ,row=0)

risultato = ttk.Button(inserisci_componente,text="INVIO", command= controllo_bottone)
risultato.grid(column=2, row=0)
#----------------------------------------------------------------------------------------

# Creazione tabella
inserisci_tabella = ttk.Frame(root)
inserisci_tabella.pack()

# Intestazione tabella
tabella= ttk.Treeview(inserisci_tabella,columns= ("componente","quantità", "prezzo"),show="headings")
tabella.grid(row=0, column=0, columnspan=3)

tabella.heading("componente", text="componente",anchor= "center")
tabella.heading("quantità", text="quantità",anchor= "center")
tabella.heading("prezzo", text="prezzo",anchor= "center")

tabella.column("componente", anchor="w")
tabella.column("quantità",anchor= "center")
tabella.column("prezzo", anchor="center")

tabella.insert("","end",values=("Processore", 1, 150.00))
tabella.insert("","end",values=("Ram", 1, 150.00))
tabella.insert("","end",values=("SSD", 1, 150.00))

#----------------------------------------------------------------------------------------------------

# Interazioni tabella

# restituzione risultati 
quantità_totale = tk.StringVar(inserisci_tabella)
totale_preventivo = tk.StringVar(inserisci_tabella)

# Label dei risultati riportati sulla tabella dopo avere premuto aggiorna
label_quantità_totale = ttk.Label(inserisci_tabella,textvariable= quantità_totale)
label_quantità_totale.grid(column=0, row=1, columnspan=1,sticky="ew")

label_totale_preventivo = ttk.Label(inserisci_tabella, textvariable= totale_preventivo)
label_totale_preventivo.grid(column=0, row=2, columnspan=1, sticky="ew")

# Elimina le righe selezionate 
elimina_riga = ttk.Button(inserisci_tabella, text= "Elimina", command= elimina_dati)
elimina_riga.grid(column=2,row=2,sticky="ne")

# Aggiorna dopo aver premuto il bottone 
pulsante_aggiorna = ttk.Button(inserisci_tabella,text="Aggiorna", command= aggiorna_riepilogo)
pulsante_aggiorna.grid(column=2, row= 1, sticky="ne")

#--------------------------------------------------------------------------------------------------------------
root.mainloop()