lista_notas = []

while True:
    nota = int(input("Insira sua nota: "))

    if nota < 0:
        break

    lista_notas.append(nota)

# a) quantidade de notas

if len(lista_notas) == 0:
    print("Nenhuma nota válida foi informada.")
else:
    print(f"Quantidade de notas: {len(lista_notas)}")

# b) notas na ordem
    print("Notas informadas:")
    for nota in lista_notas:
        print(nota)

# c) média
media = sum(lista_notas) / len(lista_notas)
print(f"Média Aritmética: {media}")

# d) quantidade acima da média

contador_acima = 0

for nota in lista_notas:
    if nota > media:
        contador_acima += 1

print(f"Quantidade de notas acima da média: {contador_acima}")