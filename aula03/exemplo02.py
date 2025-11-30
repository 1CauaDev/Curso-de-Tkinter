#Exemplo03:Carregar imagens 
import tkinter as tk
from tkinter import ttk, PhotoImage

def centralizar_imagem(event=None):
    largura_janela = janela.winfo.width()
    altura_janela = janela.winfo.height()
    
    largura_imagem = imagem.width()
    altura_imagem = imagem.height()
    
    posicao_x = (largura_janela - largura_imagem) //2
    posicao_y = (altura_janela - altura_imagem) // 2
    
    lbl_imagem.place(x=posicao_x , y=posicao_y) 
    
#criar janela
janela = tk.Tk()
janela.title("Exibir imagem")
janela.geometry("400x250")
#carregar imagem
imagem = PhotoImage(file="android-chrome-192x192.png")

#Criar Label e exibir imagem

lbl_imagem = ttk.Label(janela,image=imagem)

#centralizar a imagem ao redimensionar a janela
janela.bind("<Configure>", centralizar_imagem)
# Inserir o label na janela
lbl_imagem.pack()

# Adicionar label comum
lbl_boson = ttk.Label(
    janela,
    text="Boson Treinamentos",
    foreground="purple",
    background="lightgreen",
    anchor="center",
    borderwidth=3,
    relief="groove"
)
lbl_boson.pack(ipadx=10,ipady=20)
# Loop principal

janela.mainloop()

    
    
     