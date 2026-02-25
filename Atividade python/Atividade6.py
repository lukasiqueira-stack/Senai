nome = input("digite seu nome:")
idade = int (input("digite a sua idade: "))

#repete quando a idade for valida
while idade > 120 and idade < 0:
    idade = int(input("idade(anos compltos - ate 120 anos): "))
dias_vida = idade * 365
print(f"{nome}, voce viveu {dias_vida}")
    

