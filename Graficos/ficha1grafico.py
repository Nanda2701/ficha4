from tkinter import *
from tkinter import Button

jan = Tk()
jan.title("Primeira janela em Tk")

#3. Altere o fundo da janela para laranja
jan["bg"] = "Light blue"

#4. Dime
jan.geometry("400x330+300+500")

#5. Não permita que a janela seja redimensionada quer na largura, quer na altura.
jan.resizable(False,False)

#6. Defina uma variável "Fonte" para as carateristicas "Comic sans MS", tamanho 14 e negrito.
fonte = ("Eat at Joe's St", 10, "bold")

#7. Altere o icone da janela para um a
jan.iconbitmap("cinel.ico")

#8.
jan.geometry("400x330+300+500")

#9.
ltexto = Label(jan, text= "Olá Python")
#ltexto.pack(side="top") ##"top", "bottom", "left", "right"
ltexto.grid(row = 0, column = 0)
#ltexto.place(x=220, y=180)

#10.
ltexto.configure(text="Olá Python seu lindo", font=fonte)

#11.coloque uma caixa de texto (Entry) na sua janela.
etexto = Entry(jan, font = fonte)
etexto.grid(row = 0, column = 1)

#12. Coloque na sua janela, um botão com texto "Sair"
#13.programe o evento do botao "Sair" para abandonar a aplicacao.
bsair = Button(jan, text="Sair",command=jan.destroy , font=fonte)
bsair.grid(row = 1, column = 0, columnspan = 2, sticky = "we", pady=10)

#14. Mude a cor de fundo do seu botao para uma a seu gosto. Dê-lhe um pequeno relevo(propriedade "bd")
#bsair["bg"] = "pink"
#bsair["bg"] = "black"
bsair.configure(bg="pink", fg="white", bd=9)

jan.mainloop()