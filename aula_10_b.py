n1 = float(input('Digite a primeira nota: \n'))
n2 = float(input('Digite a segunda nota: \n'))
m = (n1 + n2)/2
print('A sua média foi {:.1f}' .format(m))
if m >= 6.0:
    print('Você foi aprovado')
else:
    print('Vai estudar seu Burro!')
