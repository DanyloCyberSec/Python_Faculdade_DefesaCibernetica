# masculino = "M"
# feminino = "F"
# while masculino != "M" or feminino != "F":
#     (str(input('Digite M para Masculino e F para feminino').upper()))
#
# solução do professor, 1ª linha: recebe, retira os espaços, coloca em maiúscula e pega apenas a primeira letra com [0]
sexo = str(input('Informe seu sexo [M/F]: \n')).strip().upper()[0]
while sexo not in 'MmFf':
    sexo = str(input('Dados inválidos, por favor digite seu sexo: \n')).strip().upper()[0]
print('Sexo {} registrado com sucesso' .format(sexo))

