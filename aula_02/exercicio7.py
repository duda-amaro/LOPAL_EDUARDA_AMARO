# Eduarda Amaro de Carvalho Souza - Exercicio 2

while True :
    numero = int(input("Digite um numero: "))
    numero2 = int(input("Digite outro numero: "))

    if numero <=0 or numero2 <=0:
        print("Não é aceito numeros menores ou iguais a zero")
        break
    elif numero > numero2:
        print("O menor numero é ", numero2,"e o maior numero é ",numero)
    elif numero < numero2:
        print("O menor numero é ",numero,"e o maior numero é ",numero2)
    elif numero == numero2:
        print("Os dois numeros são iguais:", numero, numero2)
    