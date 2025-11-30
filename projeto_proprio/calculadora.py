import tkinter as tk

def adicionar(valor):
   entrada.insert(tk.END, valor)
   
def calcular():
    try:
        resultado = eval(entrada.get())
        entrada.delete(0,tk.END)
        entrada.insert(tk.END, str(resultado))
    except:
        entrada.delete(0, tk.END)
        entrada.insert(tk.END, "Erro")
        
def limpar():
    entrada.delete(0, tk.END)
    
#janela principal   
janela = tk.Tk()
janela.title("Calculadora")
janela.geometry("600x500")
janela.resizable(False,False)

#janela icon
janela.iconbitmap("imagens/calculadora.ico")

#Criando caixa de texto
entrada = tk.Entry(janela, width=16, font=('Arial', 24), justify="right")
entrada.pack(fill="both", padx=10, pady=10)

#frame para os botões
frame = tk.Frame(janela)
frame.pack()

#botões da calculadora
botoes = [
    "7", "8", "9", "/",
    "4", "5", "6", "*",
    "1", "2", "3", "-",
    "0", ".", "=", "+","C"
] 
#colocando cores nos botões

cores = {
    "C": "#FF6347",
    "=": "#4dff4d",
    "/": "#ffa500",
    "*": "#ffa500",
    "-": "#ffa500",
    "+":"#ffa500",
    
}

#Criando uma linha     

linha = 0
coluna = 0 
for botao in botoes :
    if botao == "=":
        comando = calcular
    elif botao == "C":
        comando = limpar
    else:
        comando = lambda x=botao:adicionar(x)
    
    cor = cores.get(botao, "#f0f0f0")
    
    tk.Button(frame,
              text=botao,
              width=5,
              height=2,
              font=('Arial', 18),
              bg=cor,
              fg="black",
              command=comando).grid(row=linha, column=coluna, padx=5, pady=5 )
    
    coluna += 1
    if coluna > 3:
        coluna = 0
        linha += 1
        
#Botão de Limpar
tk.Button(janela, text="Limpar", font=('Arial', 18),
          command=limpar).pack(fill="both", padx=10,pady=10)

janela.mainloop() 