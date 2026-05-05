lista = []

for i in range (1,11):
    numero = int(input(f"Digite o {i}º número inteiro: "))
    lista.append(numero)

media = sum(lista) / len(lista)

soma_pares = 0
for numero in lista:
    if numero % 2 == 0:
        soma_pares += numero

print(f"Média: {media}")
print(f"Somatório: {soma_pares}")