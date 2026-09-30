from tkinter import *
from time import strftime

def relogio():
    hora = strftime("%H:%M:%S") #12:00:00
    drelogio.config(text=hora)
    drelogio.after(1000, relogio)

def limpar():
    lnome.delete(0, "end")
    anome.config(text="")
    lmorada.delete(0, "end")
    imorada.config(text="")
    anome.focus()

def dados():
    nome = lnome.get()
    morada = lmorada.get()
    anome.config(text=f"Nome: {nome}")
    imorada.config(text=f"Morada: {morada}")



########################### Script inicial ######################################3
caixa = Tk()
caixa.title("Exercicio 15 Ficha 1")
caixa.geometry("350x400")
caixa.iconbitmap("logopy.ico")


#Definição de zonas da caixa

f1 = Frame(caixa)
f2 = Frame(caixa)
f3 = Frame(caixa)
f4 = Frame(caixa)

f1.pack(pady=10)
f2.pack(pady=10)
f3.pack(pady=10)
f4.pack(pady=10)

##F1
anome = Label(f1,text="Nome:")
lnome = Entry(f1)
anome.grid(row=0,column=0)
lnome.grid(row=0,column=1)

imorada = Label(f1,text="Morada:")
lmorada = Entry(f1)
imorada.grid(row=1,column=0)
lmorada.grid(row=1,column=1)

##F2
zdados = Button(f2, text="Ler Dados", width=10, command=dados)
zlimpar = Button(f2, text="Limpar", width=10, command=limpar)
zsair = Button(f2, text="Sair", bg="red", fg="white", command=caixa.destroy)
zdados.grid(row=0, column=0, padx=5)
zlimpar.grid(row=0, column=1, padx=5)
zsair.grid(row=0, column=2, padx=5)

##F3
texto = Label(f3, text=" Os dados lidos são: ")
tnome = Label(f3, text=" Solvenag Meu Amo! ")
tmorada = Label(f3, text=" Bom Dia Meu Povo! ")

texto.grid(row=0,column=0, sticky="w")
tnome.grid(row=1,column=0, sticky="w")
tmorada.grid(row=2,column=0, sticky="w")

##F4
drelogio = Label(f4, text= "12:00:00", font=("Ariel", 14, "bold") )
drelogio.pack(side="right")
relogio() #chama a funcão relogio para atualizar a hora

anome.focus()






caixa.mainloop()


