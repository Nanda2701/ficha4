from tkinter import *

fonte1 = ("Comic Sans MS", 14)
fonte2= ("Arial", 16, "bold")
################################################
janela = Tk()
janela.title("A minha 1ª Janela")
#janela.iconbitmap("Vida.ico")
janela.geometry("800x500")
janela.resizable(True,False)

b1 = Button(janela, text="Entrar", font=fonte1,
            width=10, bg="salmon", fg="white",
            command=janela.destroy)
b2 = Button(janela, text="Sair", font=fonte2,width=10, bg="salmon", fg="white",
            command=janela.destroy)

#b1.place(x=600, y=400)
b2.pack(side="bottom")
b1.pack(side="top")


janela.mainloop()
