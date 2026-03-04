maior = float()
menor = float()
soma = 0
acima_100 = 0
for cont in range(10):
    temperatura = float(input(f"Digite a {cont + 1}ª temperatura:"))
    soma += temperatura
    if cont == 0:
        maior = temperatura
    if temperatura > maior:
        maior = temperatura
    if temperatura < menor:
        menor = temperatura
    if temperatura > 100:
        acima_100 += 1
        
media = soma/cont

print(f"A maior temperatura foi {maior} ")
print(f"a menor temperatura foi {menor} ")
print(f"A média de temperatura foi {media} ")
print(F"A temperatura ultrapassada 100C {acima_100} vezes")