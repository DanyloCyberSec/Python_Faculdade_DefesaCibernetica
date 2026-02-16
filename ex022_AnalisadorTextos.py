#solicita a entrada do nome completo e retira os espaços anteriores e posteriores ao nome
nome = str(input('Digite seu nome competo para ser analisado: \n')).strip()
print('Analizando seu nome...')
print('Seu nome em maiúscula é {}' .format(nome.upper()))
print('Seu nome em minúscula é {}' .format(nome.lower()))
#conta os espaços internos e exclui eles da contagem para mostrar quantas letras o nome possui
print('Seu nome tem um total de {} letras' .format(len(nome) - nome.count(' ')))
# Forma 1 = ele busca o primeiro espaço (que delimita o final do primeiro nome) e mostra a contagem até o espaço
print('Seu primeiro nome tem {} letras '.format(nome.find(' ')))
# Forma 2 = Usando o "split" para separar os nomes, criando uma lista salva na variável "separa"
separa = nome.split()
print('Seu primeiro nome é {} e ele tem {} letras' .format(separa[0], len(separa[0])))


