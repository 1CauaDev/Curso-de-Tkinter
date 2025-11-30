import tkinter as tk

#criar janela principal
janela = tk.Tk ()
janela.title("Botão com Imagem")
janela.geometry("300x300")

#Fechar a janela
def fechar_janela():
    janela.destroy()
#botao com imagem

#carregar imagem
imagem_botao = tk.PhotoImage(file="bugdroid.png")
botao_imagem = tk.Button(janela, image= imagem_botao, command=fechar_janela, bg="white", fg="black", border=5)
botao_imagem.pack(pady=10)

# Exibir a janela
janela.mainloop()    
