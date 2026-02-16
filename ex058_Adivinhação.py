from random import randint
computador = randint(0, 10)
contador = 1
jogador = int(input('Tente adivinhar em qual número eu pensei, entre 0 e 10: \n' ))
while computador != jogador:
    contador += 1
    if computador < jogador:
        jogador = int(input('Menos, tente um número menor... \n'))
    elif jogador < computador:
        jogador = int(input('Mais, tente um número maior... \n '))
print("Parabéns, você acertou com {} tentativas!" .format(contador))



