r1 = int(input('Digite o tamanho da primeira reta: \n'))
r2 = int(input('Digite o tamanho da segunda reta: \n'))
r3 = int(input('Digite o tamanho da terceira reta: \n'))
if ((r1 + r2)>r3) and ((r2 + r3)>r1) and ((r1 + r3)>r2):
    print("As retas de medidas {},{} e {}cm são capazes de formar um triângulo.".format(r1, r2, r3))
else:
    print("As retas de medidas {},{} e {}cm não são capazes de formar um triângulo.".format(r1, r2, r3))

