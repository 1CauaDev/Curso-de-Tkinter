import tkinter as tk
from tkinter import ttk

#criar a janela 
janela = tk.Tk()
janela.title("Exemplo de pack")

#criar botões
btn1 = ttk.Button(janela,text="Botao 1")
btn2 = ttk.Button(janela,text="Botao 2")
btn3 = ttk.Button(janela,text="Botao 3")
btn4 = ttk.Button(janela,text="Botao 4")

btn1.pack(side="bottom")
btn2.pack(side="bottom")
btn3.pack(side="bottom")
btn4.pack(side="bottom")
# criar um loop 
janela.mainloop()

