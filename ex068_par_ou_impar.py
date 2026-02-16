
from random import randint
print('=-'* 30)
print('Vamos jogar par ou ímpar?')
print('=-' * 30)
contador = 0
while True:
    v = int(input('Digite um valor:  '))
    c = str(input('Par ou Ímpar? [p/i] '))
    if c != str('i') and c != str('p'):
        print('opção inválida, comece novamente!!!')
    computador = randint(0, 10)
    total = (v + computador)
    if total % 2 ==0:
        result = 'PAR'
    else:
        result = 'IMPAR'
    print(15 * '-')
    print(f'Você jogou {v} e o computador jogou {computador}. Total de {total} deu {result}')
    print(15 * '-')
    if c == 'p' and result == 'PAR' or c == 'i' and result == 'IMPAR':
        contador += 1
        print('Você ganhou!')
    else:
        print('Você perdeu!!')
        print('=-=-' * 15)
        print(f'GAME OVER, você venceu {contador} vezes!')
        break


#Resolução do professor:
from random import randint
v = 0
while True:
    jogador = int(input('Diga um valor'))
    computador  = randint(0, 10)
    total = jogador + computador
    tipo = ''
    while tipo not in 'PI':
        tipo = str(input('Par ou Ímpar? [P/I] ')).strip().upper()[0] #o [0] pega somente a primeira letra#
    print(f'Você jogou {jogador} e o computador {computador}. Total de {total} ', end='')
    print('DEU PAR' if total % 2 == 0 else 'DEU ÍMPAR')
    if tipo == 'P':
        if total % 2 == 0:
            print('Você Venceu! ')
            v += 1
        else:
            print('Você Perdeu! ')
            break
    elif tipo == 'I':
        if total % 2 == 1:
            print('Você Venceu! ')
            v += 1
        else:
            print('Você Perdeu! ')
            break
    print('Vamos jogar novamente...')
