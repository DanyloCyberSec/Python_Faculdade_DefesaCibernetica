print('Digite dois números para serem comparados:')
num1 = int(input('Digite o primeiro número: \n'))
num2 = int(input('Digite o segundo número: \n'))
if num1 > num2:
    print('O número {} é maior do que o número {}. ' .format(num1, num2))
elif num1 < num2:
    print('O número {} é maior do que no número {}.' .format(num2, num1))
else:
    print('Os números {} e {} são iguais!' .format(num1, num2))

