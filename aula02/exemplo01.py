import tkinter as tk

janela = tk.Tk()
janela.title("Janela Principal")
janela.geometry("600x300+200+100")
janela.config(background="lightblue")

#janela.maxsize(1200,600)

#janela.minsize(400,300)

#janela.resizable(False,False)

#janela.state('zoomed')

#janela.attributes('-alpha', 0.6)

janela.iconbitmap("imagem.ico")

janela.mainloop()

#Exemplo 02: Abrir outra janela ao clicar na janela principal