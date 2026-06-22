# Eduarda Amaro de Carvalho Souza - Exercicio 4 

numero = int(input("Digite um número inteiro positivo: "))

if numero <= 0:
    print("Digite um numero positivo, por favor")

else:
    for divisor in range(1, numero + 1):
        if numero % divisor == 0:
            print("Os numeros divisores são", divisor)