
from math import hypot
co = float(input('Digite o cateto oposto '))
print(f'Cateto oposto:  {co};')
ca = float(input('digite o cateto adjacente '))
print(f'Cateto adjacente:  {ca}.')
hi = hypot(co, ca)
print('A hipotenusa irá medir {:.2f}.'.format(hi))
