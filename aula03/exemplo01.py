#Exemplo 01 : Label Simples
import tkinter as tk

janela = tk.Tk()
janela.geometry("300x200")
janela.title("Uso de Labels")

#Criar um label
label = tk.Label(janela,text="Aula de labels")

#Empacotar o label na janela
label.pack()
# Loop principal
janela.mainloop()