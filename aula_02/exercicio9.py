# Eduarda Amaro de Carvalho Souza - Exercicio 4

soma_pares = 0
soma_impares = 0
contador = 1

while True:
        
        numero = int(input("Digite um número: "))
        
        if numero > 1000:
            break
            
        if numero > 0:
            if numero % 2 == 0:
                soma_pares += numero
            else:
                soma_impares += numero
        else:
             print("Digite um número positivo.")
print("-" * 30)
print(f"Soma dos números pares: {soma_pares}")
print(f"Soma dos números ímpares: {soma_impares}")
print("-" * 30)