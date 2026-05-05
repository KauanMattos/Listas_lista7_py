pares = []
impares = []

for i in range(1,11):
    numero = int(input(f"Digite o {i}º número inteiro: "))

    if numero % 2 == 0:
        pares.append(numero)
    else:
        impares.append(numero)

print(f"Lista de números pares: {pares}")
print(f"Lista de números ímpres: {impares}")