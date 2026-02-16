from datetime import date
ano = int(input('Digite o ano do seu nascimento \n'))
atual = int(date.today().year)
idade = atual - ano
if idade <= 9:
    print('{} anos, categoria MIRIM!' .format(idade))
elif idade <= 14:
    print('{} anos, categoria Infantil!' .format(idade))
elif idade <= 19:
    print('{} anos, categoria JUNIOR!' .format(idade))
elif idade <= 20:
    print('{} anos, categoria SÊNIOR!' .format(idade))
else:
    print('{} anos, categoria MASTER!' .format(idade))

