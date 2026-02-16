print('Vamos começar? Digite os valores solicitados: \n')
casa = float(input('Digite o valor da casa que deseja comprar: \n'))
salario = float(input('Digite o seu salário mensal: \n '))
prazo = float(input('Digite em quantos anos deseja financiar o seu imóvel: \n'))
prestação = float(casa/(prazo*12))
print('O valor da mensalidade do seu imóvel será R${:.2F}.'.format(prestação))
if prestação >= (salario/100)*30:
    print('Não poderemos efetivar seu empréstimo pois sua parcela (R${:.2f}) \n excede 30% do valor do seu salário (R${:.2f})'.format(prestação, salario))
else:
    print('O valor da sua parcela (R${:.2f}) ficou abaixo de 30% do seu salário (R${:.2f}),\n seu empréstimo foi aprovado, Parabéns!'.format(prestação, salario))

