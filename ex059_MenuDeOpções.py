n1 = int(input('Digite o primeiro número: '))
n2 = int(input('Digite o segundo número: '))
menu = """[ 1 ] SOMAR
[ 2 ] MULTIPLICAR
[ 3 ] MAIOR
[ 4 ] NOVOS NÚMEROS
[ 5 ] SAIR DO PROGRAMA"""
print(menu)
opção = int(input('QUAL É A SUA OPÇÃO?\n'))
while opção != 5:
    if opção == 1:
        operação = n1 + n2
        print('A soma entre {} e {} é {}' .format(n1, n2, operação))
        print(menu)
        opção = int(input('QUAL É A SUA OPÇÃO?\n'))
    elif opção == 2:
        operação = n1 * n2
        print('A multiplicação entre {} e {} é {}' .format(n1, n2, operação))
        print(menu)
        opção = int(input('QUAL É A SUA OPÇÃO?\n'))
    elif opção == 3:
        if n1 > n2:
            print('{} é maior do que {}' .format(n1, n2))
            print(menu)
            opção = int(input('QUAL É A SUA OPÇÃO?\n'))
        elif n1 < n2:
            print('{} é maior do que {}' .format(n2, n1))
            print(menu)
            opção = int(input('QUAL É A SUA OPÇÃO?\n'))
        else:
            print('{} é igual a {}'.format(n1, n2))
            print(menu)
            opção = int(input('QUAL É A SUA OPÇÃO?\n'))
    elif opção == 4:
        n1 = int(input('Digite o primeiro número: '))
        n2 = int(input('Digite o segundo número: '))
        print(menu)
        opção = int(input('QUAL É A SUA OPÇÃO?\n'))
    else:
        print('Opção inválida...\n digite outra opção: \n')
        print(menu)
        opção = int(input('QUAL É A SUA OPÇÃO?\n'))
print('Obrigado por usar o nosso programa!')