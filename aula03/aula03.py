#Exemplo 02
import tkinter as tk
from tkinter import ttk

janela = tk.Tk()
janela.geometry("300x200")
janela.title("Uso de Labels")

#Mostrar um label comum
label1 = ttk.Label(
    janela,
    text = "Texto do label 1",
    font =("Helvetica",18)
)
label1.pack(ipadx=10, ipady=30)

#segundo label
label2 = ttk.Label(
    janela,
    text="Texto do label 2",
    font=("Arial", 20),
    foreground="Blue"
)
label2.pack(ipadx=10, ipady=60)

#main loop

janela.mainloop()
