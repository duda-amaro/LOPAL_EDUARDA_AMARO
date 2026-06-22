# Eduarda Amaro de Carvalho Souza - Exercicio 1

numero = 0
numero2 = 0

while numero >= 0 and numero2 >= 0:
    numero = int(input("Digite um numero: "))
    numero2 = int(input("Digite outro numero: "))

    if numero <= 0 or numero2 <= 0:
        print("Não é aceito numeros negativos")
    else:
        print("A soma dos numeros é igual a ", numero + numero2,", já a media dos numeros é igual a", numero + numero2 / 2)