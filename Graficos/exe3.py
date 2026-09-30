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

zona = LabelFrame(jan, text="Escolha o sexo....")
zona.pack(expand=True, fill=BOTH,padx=50,pady=50)


r1 = Radiobutton(zona, text="Feminino",
                 value=1, variable=varS)
r2 = Radiobutton(zona, text="Masculino",
                 value=2, variable=varS)
r3 = Radiobutton(zona, text="NS/NR",
                 value=3, variable=varS)

r1.select()
r1.pack(anchor="w")
r2.pack(anchor="w")
r3.pack(anchor="w")


botao = Button(jan, text="Ver escolha", command=ver)
botao.pack()

jan.mainloop()
