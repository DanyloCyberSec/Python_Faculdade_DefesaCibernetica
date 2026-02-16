# acumulador para ir pegando e somando cada número
soma = 0
#contador para guardar quantos números de fato foram utilizados
conta = 0
for numero in range(0, 501):
    if numero % 2 != 0 and numero % 3 == 0:
        conta += 1
        soma += numero
print('A soma total de todos os {} valores é {}' .format(conta, soma))

