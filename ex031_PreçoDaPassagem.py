dist = int(input('Digite a distância da sua viagem em km: \n'))
if dist <= 200:
    v1 = dist * 0.5
    print('O preço da sua passagem é R${:.2f}.' .format(v1))
else:
    v2 = dist * 0.45
    print('O preço da sua passagem é R${:.2f}.' .format(v2))
print('Obrigado por viajar conosco, desejamos uma boa viajem!')
