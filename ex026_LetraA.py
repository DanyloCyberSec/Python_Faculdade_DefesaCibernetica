frase = str(input('Digite a sua frase:  \n')).strip().upper()
print('A letra a aparece {} vezes na sua frase' .format(frase.count('A',)))
print('A primeira letra A apareceu na posição {}' .format(frase.find('A')+1))
print('A última letra A apareceu na posição {}' .format(frase.rfind('A')+1))
