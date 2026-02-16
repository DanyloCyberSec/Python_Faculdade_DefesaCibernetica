from random import randint
computador = randint(0, 10)
print('Acabei de pensar em um número entre 0 e 10, tente adivinhar qual foi... \n')
acertou = False
palpites =  0
while not acertou:
    jogador = int(input('Qual é o seu palpite? \n'))
    palpites += 1
    if jogador == computador:
        acertou = True
    else:
        if jogador < computador:
            print('mais...')
        elif jogador > computador:
            print("menos...")
print('Acertou com {} palpites!' .format(palpites))
