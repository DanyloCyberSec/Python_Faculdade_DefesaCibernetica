#minha resolução:
from math import factorial
numero = int(input('Digite um número para calcular o seu fatorial, para sair digite 0: \n'))
while numero != 0:
    resultado = factorial(numero)
    for n in str(resultado):
        print(n)
    print('O fatorial de {} é {}'.format(numero, resultado))
    numero = int(input('Digite um número para calcular o seu fatorial, para sair digite 0: \n'))
