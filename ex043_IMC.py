peso = float(input('Para começar digite seu peso atual em kg: \n'))
altura = float(input('Agora digite sua altura: \n'))
imc = peso/(altura * altura)
imc = round(imc, 2)
print(imc)
if imc < 18.5:
    print('Abaixo do peso')
elif 18.5 <= imc < 25:
    print('Peso Ideal')
elif 25 <= imc < 30:
    print('Sobrepeso')
elif 30 <= imc < 40:
    print('Obesidade')
else:
    print('Obesidade Mórbida')
