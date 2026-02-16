while True:
    print('Você está no primeiro laço')
    opcao1 = input('Deseja sair dele? Para isso, digite SIM  \n')
    if opcao1 == 'SIM':
        break #break do primeiro laço
    else:
        while True:
            print('Você está no segundo laço. ')
            opcao2 = input('Deseja sair dele? Para isso digite SIM.')
            if opcao2 == 'SIM':
                break # break do segundo laço
        print('Você saiu do segundo laço.')
print('Você saiu do primeiro laço')
