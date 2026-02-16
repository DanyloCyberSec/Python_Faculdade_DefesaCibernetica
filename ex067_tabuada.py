while True:
    num = int(input('quer ver a tabuada de qual número? '))
    print(20 * '-*-*-')
    if num > 0:
        for c in range(1, 11):
            tabuada = c * num
            print(f'{num} X {c} = {tabuada}')
        print(20 * '-*-*-*')
    else:
        break
print('Obrigado por brincar com a gente!')
"""
Resolução do professor:
while True:
    n = int(input('quer ver a tabuada de qual valor? '))
    if n < 0:
        break
    print(30 * '-')
    for c in range(1, 11):
        print(f'{n} X {c} = {n*c}')
    print(30 * '-')
print('Programa Tabuada Encerrado. Obrigado e volta sempre.')

"""