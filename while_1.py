print("antes while")
palavra = input('entre com uma palavra: \n')
while palavra != "sair":
    print('dentro while')
    palavra = input ('Digite sair para encerrar o laço: \n')
print('Você digitou sair e agora está fora do laço')
