n1 = int(input('Digite o primeiro número:'))
n2 = int(input('Digite o segundo número: '))
n3 = int(input('Digite o terceiro número: '))
lista = [n1, n2, n3]
lista.sort()
menor = lista[0]
maior = lista[2]
print('O número {} é menor,e o número {} é maior'.format(menor, maior))


