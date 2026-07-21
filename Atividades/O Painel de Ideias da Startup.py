ideias = []
opcao = ''

while opcao != '3':

    print()
    print('==============================')
    print('=============MENU=============')
    print('==============================')
    print('1-| Adicionar uma ideia |')
    print('2-| Listara todas as ideias |')
    print('3-| Sair |')
    print('==============================')
    print()

    opcao = input('Escolha uma das opções: ')

    if opcao == '1':
        adicionar_ideia = ideias.append(input('Adicione uma nova ideia: '))
        print() 
    
    elif opcao == '2':
      total = len(ideias)
      print(f'Total de ideias colocadas: {total}')
      print()

      for i in ideias:
            print(f'ideia : {i}')
        
    elif opcao == '3':
       print('!Procedimento encerrado!')

    else:
       print('Opcao invalidad')  
