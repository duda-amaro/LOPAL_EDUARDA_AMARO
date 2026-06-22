# Eduarda Amaro de Carvalho Souza - Exercicio 10

valor1 = float(input("Digite o primeiro numero: "))

valor2 = float(input("Digite o segundo numero: "))

valor3 = float(input("Digite o terceiro numero: "))


if valor1 + valor2 == valor3 or valor2 + valor3 == valor1 or valor3 + valor1 == valor2:
    print ("Esses valores não formam um triangulo")

elif valor1 + valor2 > valor3 or valor2 + valor3 > valor1 or valor3 + valor1 > valor2:
    print ("Esses valores não formam um triangulo")

elif valor1 == valor2 or valor2 == valor3 or valor1 == valor3:
    print ("Esse é um triangulo isosceles")

elif valor1 == valor2 and valor2 == valor3:
    print ("Esse é um triangulo equilatero")

elif valor1 != valor2 and valor2 != valor3:
    print ("ESse é um triangulo escaleno")
