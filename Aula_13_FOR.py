# for c in range(0, 7):
#     print(c)
# print('FIM')
#
# n = int(input('Digite um número: \n'))
# for c in range(0, n+1):
#     print(c)
# print('FIM')

# i = int(input('Inicio: '))
# f = int(input('Fim:'))
# p = int(input('Passo: '))
# for c in range(i, f+1, p):
#     print(c)
# print('FIM')

# o programa vai pedir o valor 'n' vezes (de acordo com o parâmetro do range,
#por estar aninhado dentro do laço!!
s = 0
for c in range(0,4):
    n = int(input('Digite um valor: '))
    s += n
print('a soma foi {} '.format(s))