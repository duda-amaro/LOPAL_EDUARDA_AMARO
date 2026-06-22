# Eduarda Amaro de Carvalho Souza - Exercicio 7

horas = float(input("Digite quantas horas você trabalhou: "))

valor_hora = 19.50
pagamento_bruto = horas * valor_hora

if pagamento_bruto >= 1500:
    imposto = pagamento_bruto * 0.10
    pagamento_descontado = pagamento_bruto - imposto
    print ("Foi recolhido o imposto de renda do seu salario! Salario:", pagamento_descontado)

else:
    print ("Não foi recolhido o imposto de renda do seu salario! Salario: ", pagamento_bruto)