a = 0
b = 0
c = 0
while True:
    print('-' * 20)
    print('CADASTRE UMA PESSOA')
    print('-' * 20)
    idade = int(input('Idade:'))
    if idade > 18:
        a += 1
    sexo = ''
    while sexo not in ['m', 'M',  'f', 'F']:
        sexo = (input('Sexo:'))
    if sexo == 'm' or sexo == 'M':
        b += 1
    if sexo == 'f' or sexo == 'F' and idade < 20:
        c += 1
    continuar = ''
    while continuar not in ['s', 'S', 'n', 'N']:
        continuar = str(input('Quer continuar [S/N]?'))
    if continuar not in ['S', 's']:
        break
print(f'{a} pessoas com mais de 18 anos,{b} homens e {c} mulheres com menos de 20 anos')
