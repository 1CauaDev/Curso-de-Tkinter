import tkinter as tk
from tkinter import ttk

janela = tk.Tk()
janela.title("Exemplo de pack")
# Criando labels
lbl1 = ttk.Label(janela, text="label 1",background="green")
lbl2 = ttk.Label(janela, text="label 2", background="yellow")
lbl3 = ttk.Label(janela, text="label 3", background="red")
lbl4 = ttk.Label(janela, text="label 4", background="cyan")

# Posicionar os Botoes
lbl1.pack(side="top", expand=True,fill="x")
lbl2.pack(side="top",pady=20)
lbl3.pack(side="top", expand=True, fill="y")
lbl4.pack(side="top", expand=True, fill="both")


janela.mainloop()