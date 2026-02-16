# Com importação das ferramentas individualmente
from math import radians, sin, cos, tan
ângulo = float(input('Digite o ângulo que você deseja:  '))
seno =  sin(radians(ângulo))
# Converte o "ângulo" em radianos e calcula o seno, o cosseno e a tangente
print('O ângulo de {}° tem o SENO de {:.2f}' .format(ângulo, seno))
cosseno = cos(radians(ângulo))
print('O ângulo de {}° tem o COSSENO de {:.2f}' .format(ângulo, cosseno))
tangente = tan(radians(ângulo))
print('O ângulo de {}° tem a TANGENTE de {:.2f}'.format(ângulo, tangente))
