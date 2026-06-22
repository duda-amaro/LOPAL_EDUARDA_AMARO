# Eduarda Amaro de Carvalho Souza - Exercicio 6

numero = int(input("Digite um numero inteiro: "))

numero2 = int(input("Digite outro numero inteiro: "))

if numero2 == 0:
    print ("Não é possivel realizar a divisão")

elif numero % numero2 == 0:
    print ("O primeiro numero é divisvel pelo segundo")

else:
    print ("O primeiro numero não é divisivel pelo segundo")