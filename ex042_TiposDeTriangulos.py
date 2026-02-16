r1 = float(input('Digite a medida da primeira reta do triângulo: \n'))
r2 = float(input('Digite a medida da segunda reta do triângulo: \n'))
r3 = float(input('Digite a medida da segunda reta do triângulo: \n'))
if ((r1 + r2) > r3) and ((r2 + r3 ) > r1) and ((r1 + r3) > r2):
    print('As tès retas formam um triângulo!')
    if (r1 == r2) and (r2 == r3) and (r1 == r3):
        print('Será um triângulo equilátero!')
    elif (r1 == r2) or (r1 == r3) or (r2 == r3):
        print('Será um triângulo isósceles')
    else:
        print('Será um triângulo Escaleno!')
else:
    print('As três reta não formam um triângulo!')
