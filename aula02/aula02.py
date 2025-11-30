
import tkinter as tk

def abrir_segunda_janela():
    segunda_janela = tk.Toplevel()
    segunda_janela.title("Segunda janela")
    segunda_janela.config(bg="#20EE70")
    
    # tamanho da janela
    largura_janela = 300
    altura_janela = 200
    
    # obter dimensões da telça do monitor
    largura_tela = segunda_janela.winfo_screenwidth()
    altura_tela = segunda_janela.winfo_screenmmwidth()
    
    # Calcularas coordenadas para centralizar a janela 2 
    
    x = (largura_tela - largura_janela) // 2
    y = (altura_tela - altura_janela) // 2
    
    # Definir a geometria
    segunda_janela.geometry(f"{largura_janela}x{altura_janela}+{x}+{y}")
    
# Criar janela principal
janela_principal = tk.Tk()
janela_principal.title("Janela Principal")
janela_principal.geometry("600x500")


# Configurar evento de click na janela Principal
janela_principal.bind("<Button-1>",lambda event:abrir_segunda_janela())

# Mainloop 
janela_principal.mainloop()
    