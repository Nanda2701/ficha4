#Tendo duas listas: nomes = ["Ana", "Bruno", "Carla"] e notas = [15, 12, 18],construa um dicionário
# que associe cada nome à respetiva nota. Apresente o dicionário.

nome = ["Ana", "Bruno", "Carla"]
notas = [15, 12, 18]
dici = {}

for pos, nome in enumerate(nome):
    nota = notas[pos]
    dici[nome] = nota
    input(dici)


