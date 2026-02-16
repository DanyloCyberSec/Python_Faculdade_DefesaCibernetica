from datetime import date
nascimento = int(input('Digite o ano do seu nascimento para verificação:'))
atual = int(date.today().year)
alista = atual - nascimento
if alista < 18:
    falta = 18 - alista
    print("Ainda faltam {} anos para você precisar se alistar no exército" .format(falta))
elif alista == 18:
    print('Você tem 18 anos, está na hora de se alistar no exército!')
else:
    atraso = alista - 18
    print('Já passou o tempo do seu alistamento militar, você está {} anos atrasado!' .format(atraso))
