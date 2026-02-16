nota1 = float(input("Digite a primeira nota: \n"))
nota2 = float(input('Digite a segunda nota:  \n' ))
media = (nota1 + nota2)/2
print('Sua média foi {:.1f}' .format(media))
if media < 5:
    print('Reprovado!')
elif media <= 6.9:
    print('Recuperação!')
elif media > 10:
    print('Erro!')
else:
    print('Aprovado!')
