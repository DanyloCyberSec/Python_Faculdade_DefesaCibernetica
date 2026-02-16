valor =  float(input('Digite o valor do produto: \n'))
forma = (int(input('Digite 1 para dinheiro e cheque, \n'
                   ' ou 2 para cartão. \n')))
desconto1 = (valor - ( valor / 100 ) * 10 )
desconto2 = (valor - ( valor / 100) * 5)
juros = ((valor / 100) *20) + valor
if forma == 1:
    print('O valor final do seu produto será R${:.2f}' .format(desconto1))
elif forma == 2:
    parcela = int(input('Agora digite em quantas parcelas deseja pagar\n'
                        '1 para pagamento à vista ou o número de parcelas: \n '))
    if parcela == 1:
        print('O valor do seu produto será R${:.2f}.' .format(desconto2))
    elif parcela == 2:
        print('O valor do seu produto será R${:.2f}.' .format(valor))
    elif parcela >= 3:
        print('O valor do seu produto será R${:.2f}' .format(juros))
    else:
        print('Ops, algo deu errado, tente novamente')
else:
    print('Ops, algo deu errado, tente novamente')
print('Obrigado por comprar com a gente!!')
