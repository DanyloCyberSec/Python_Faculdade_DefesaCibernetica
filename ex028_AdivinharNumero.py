# #minha versão
# from random import choice
# num = ['1', '2', '3', '4', '5' ]
# n1 = random.choice(num)
# n2 = str(input('Tente adivinhar qual número o computador escolheu, de 1 a 5: \n'))
# if n1 == n2:
#     print('obrigado por brincar!')
#     print('Você acertou, o número é {}' .format(n2))
# elif n2 > '5':
#     print('Falei de um a cinco, jumento!!!!!!')
# else:
#     print('obrigado por brincar!')
#     print('Você errou, o número era {}, tente novamente' .format(n1))
# print('Beijo, tchau!')


#versão do professor:


from random import randint
computador = randint(0,5)
jogador = into(input())
print('pensei no número {}' .format(computador))
