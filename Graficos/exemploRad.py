from tkinter import *

def ver():
    #obter texto estatico a partir do valeu.
    x= varS.get()
    if x == 1:
        sexo = "Feminino"
    else:
        sexo = "Masculino"

    if r1.cget("text"):
        texto = r1["text"]
    else:
        texto = r2["text"]
    print(texto)


################################################################
jan = Tk()
jan.geometry("300x300")

varS = IntVar() #variavel que partillha valor no grupo dos sexos
varN = IntVar() #variavel que partilha valor no grupo das nacionalidades

r1 = Radiobutton(jan, text="Feminino",
                 value=1, variable=varS)
r2 = Radiobutton(jan, text="Masculino",
                 value=2, variable=varS)
r3 = Radiobutton(jan, text="Brasileiro",
                 value=1, variable=varN)
r4 = Radiobutton(jan, text="Português",
                 value=2, variable=varN)


r1.pack()
r2.pack()
r3.pack()
r4.pack()

botao = Button(jan, text="Ver escolha", command=ver)
botao.pack()

jan.mainloop()









