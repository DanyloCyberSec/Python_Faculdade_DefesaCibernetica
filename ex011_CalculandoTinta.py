import math
from math import ceil
l = float(input('Digite a largura da sua parede:\n'))
a = float(input('Digite a altura da sua parede: \n'))
parede = l * a
paredeUp = math.ceil(parede)
tinta = paredeUp / 2
print('Para pintar a sua parede de {:.2f}m² são necessários {:.2f} litros de tinta' .format(parede, tinta))

