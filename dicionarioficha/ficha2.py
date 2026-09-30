#Dada uma frase, conte quantas vezes cada palavra aparece e guarde o
#resultado num dicionário {palavra: contagem}. Apresente o dicionário.


frase = "Voltamos a aula meu Deus . Vamos meu amigos para cima!"
lista = frase.split()
dici = {}

for palavra in lista:
    if palavra in dici: #se palavra existe no dicionário
        dici[palavra] = dici[palavra] + 1
    #acrescenta a palavra com contador a 1

    else: #a palavra ainda não existe no dicionário
        dici[palavra] = 1  #1ª vez que a palavra apareceu

print(dici)
