# Eduarda Amaro de Carvalho Souza - Exercicio 5

estoque = {"Mouse": 89.90, "Teclado": 129.00, "Monitor": 899.00}
produto = input("Digite o nome de um produto: ")

if produto in estoque:
        print ("Preço do produto: ", estoque[produto])

else:
        print ("Produto não encontrado")