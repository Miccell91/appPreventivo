import tkinter as tk
from tkinter import ttk, messagebox
from componenti import aggiungi_componente

#Impostazione finestra
root = tk.Tk()
root.title("AppPreventivo")
root.geometry("640x380")
root.minsize(400, 300)


# Funzioni

def gestisci_inserimento():
    nome_componente = cattura_nome_componente.get()
    try:
      quantità = int(cattura_quantità.get())
      prezzo = float(cattura_prezzo.get())
      
    except ValueError:
      messagebox.showinfo(title="Errore",message="Valore non valido")
      return

    inserimento = aggiungi_componente(nome_componente,quantità,prezzo)
    if isinstance(inserimento, dict):
     
     cattura_nome_componente.delete(0,tk.END)
     cattura_quantità.delete(0,tk.END)
     cattura_prezzo.delete(0,tk.END)    
     
     return tabella.insert("","end",values=(inserimento["nome_componente"],inserimento["quantità"],inserimento["prezzo"]))
     
    
    else:
     messagebox.showinfo(title="Errore",message= inserimento)
       
    
# Impostazione Widget inserimento componenti
inserimento_componente = ttk.Frame(root)
inserimento_componente.pack()

ttk.Label(inserimento_componente, text= "Inserimento componente").grid(column=1, row=0)

ttk.Label(inserimento_componente,text="Nome componente").grid(column=0,row=1)
cattura_nome_componente = ttk.Entry(inserimento_componente)
cattura_nome_componente.grid(column=1,row=1)

ttk.Label(inserimento_componente, text="Quantità").grid(column=2,row=1)
cattura_quantità =ttk.Entry(inserimento_componente)
cattura_quantità.grid(column=3,row=1)

ttk.Label(inserimento_componente,text="Prezzo").grid(column=4,row=1)
cattura_prezzo = ttk.Entry(inserimento_componente)
cattura_prezzo.grid(column=5, row=1)


bottone_inserimento = ttk.Button(inserimento_componente,text="INSERISCI",command= gestisci_inserimento)
bottone_inserimento.grid(column=5, row=2)




# Impostazione Widget tabella
inserisci_tabella = ttk.Frame(root)
inserisci_tabella.pack()

ttk.Label(inserisci_tabella,text="Elenco componenti").grid(column=2, row=0)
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


root.mainloop()
