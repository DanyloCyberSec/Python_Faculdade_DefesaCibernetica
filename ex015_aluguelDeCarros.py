dias = int(input('Quantos dias alugado?  '))
dist = float(input('Quantos Km rodados?    '))
preco = (dias * 60) + (dist * 0.15)
print('O total a pagar é {:.2f}'.format(preco))