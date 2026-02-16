# Usando a ferramenta "factorial" do módulo "math"
# from math import factorial
# n = int(input('Digite o valor para calcular o seu fatorial: \n'))
# f = factorial(n)
# print('O fatorial de {} é {}.' .format(n, f))

#sem o módulo "math"
#fatorial sempre começa nele mesmo, por isso contador "c" e variável "f" recebe 1 para calcular o fatorial :
n = int(input('Digite um número para calcular o seu fatorial: \n'))
c = n
f = 1
print('Calculando {}! = '.format(n), end='')
#final do cálculo é quando chega em '0'
while c > 0:
    print('{} '.format(c), end='')
    # print com condição para mostrar o 'X', mas não no final das operações, onde será mostrado "=" (apenas estético):
    print('X ' if c > 1 else ' = ' ,end='')
    # "f" (variável armazenando fatorial) recebe ele mesmo multiplicado pelo contador para calcular o fatorial sem a biblioteca "math"
    f *= c
    # contador recebe ele mesmo e subtrai 1 até que chegue no 0 pedido pelo while
    c -= 1
print('{}' .format(f))
