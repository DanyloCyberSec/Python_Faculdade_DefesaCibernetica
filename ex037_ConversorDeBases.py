numero = int(input('Digite o número que deseja converter: \n'))
option = int(input('Digite "1" para converter para binário,\n "2" para octal e "3" para hexadecimal: \n'))
if option == 1:
    print('O número em binário é {}.' .format(bin(numero)[2:]))
elif option == 2:
    print('O número em octal é {}' .format(oct(numero)[2:]))
elif option == 3:
    print('O número em hexadecimal é {}' .format(hex(numero)[2:]))
else:
    print('Opção inválida, tente novamente!')
