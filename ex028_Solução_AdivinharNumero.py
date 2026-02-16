from random import randint
from time import sleep
computador = randint(0, 5) #o PC escolhe um número de 0 a 5
print('Estou pensando em um número entre 0 e 5. Tente adivinhar: \n')
jogador = int(input('Em que número eu pensei? \n'))
# print(('Processando:'))
# sleep(1)
# print('.')
# sleep(1)
# print('.')
# sleep(1)
if jogador == computador:
    print('Parabéns, você adivinhou!!! O número foi {}!!!'.format(jogador))
else:
    print('Você não conseguiu adivinhar! Eu pensei no número {}, e não no {}!' .format(computador, jogador))
