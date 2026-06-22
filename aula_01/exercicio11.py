# Eduarda Amaro de Carvalho Souza - Exercicio 11

nota1 = float(input("Digite sua primeira nota: "))

nota2 = float(input("Digite sua segunda nota: "))

nota3 = nota1 + nota2

if nota3 / 2 >= 7:
    print ("Aprovado!")

elif nota3 / 2 >= 3 and nota3 / 2 < 7:
    print ("Recuperação!")

else:
    print ("Reprovado!")