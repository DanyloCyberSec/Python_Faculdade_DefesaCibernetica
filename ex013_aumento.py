sal = float(input('Digite o salário atual do funcionário:\n'))
aumento = sal * 0.15
salNovo = sal + aumento
print('O salário de R${:.2f}, com o aumento de 15% ficará R${:.2f}'.format(sal, salNovo))