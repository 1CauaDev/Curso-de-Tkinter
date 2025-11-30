# Widget Button
import tkinter as tk
from datetime import date,datetime


def mostrar_data():
    hoje = date.today()
    texto_data.set(hoje.strftime("%d/%m/%Y"))
def mostrar_hora():
    agora = datetime.now()
    texto_hora.set(agora.strftime("%H:%M:%S"))
    
# Criar janela principal
janela = tk.Tk()
janela.title("Mostrar a Data")
janela.geometry("400x200")

# Variavel para armazenar o texto do label
texto_data = tk.StringVar()
texto_hora = tk.StringVar()

#Labell

label_data = tk.Label(janela, textvariable=texto_data, font=("Arial", 14))
label_data.pack(pady=10)

#Label Hora
label_hora = tk.Label(janela, textvariable=texto_hora, font=("Arial", 14), fg="red")
label_hora.pack(pady=10)

# Criar botão 
botao_data = tk.Button(janela, text="Mostrar Data", command=mostrar_data, bg="blue", fg="white")
botao_data.pack(pady= 5)

# Botao para Hora
botao_hora = tk.Button(janela, text="Mostrar Hora", command=mostrar_hora,bg="green", fg="white")
botao_hora.pack(pady=5)

# Exibir a janela
janela.mainloop()

