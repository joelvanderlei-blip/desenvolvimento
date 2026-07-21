projetos_registrados = []
opcao = ''

while opcao != '3':
    # Exibe o menu
    print("\n--- Menu de Ideias da Startup ---")
    print("1. Cadastrar Ideia Completa")
    print("2. Listar Projetos e Soma Total")
    print("3. Sair")

    opcao = input("Escolha uma opção (1-3): ")

    if opcao == '1':
        print(' novo cadastro: ')
        nome_proj = input('nome do projeto: ')
        area = input('Área de atuação: ')
        faturamento_est = float(input('Digite o seu faturamento: '))

        novo_projeto = {
            "nome": nome_proj,
            "area": area,
            "faturamento": faturamento_est
        }

        projetos_registrados.append(novo_projeto)
        print(f"Ideia '{nome_proj}' cadastrada com sucesso!")
    
    elif opcao == '2':

        print("--- Lista de Projetos ---")
        
        if not projetos_registrados:
            print("Nenhum projeto cadastrado.")
        else:
            soma_total = 0.0
            for i in projetos_registrados:
                print(f"\nProjeto {i}:")
                print(f"  Nome: {projetos_registrados ['nome']}")
                print(f"  Área: {projetos_registrados ['area']}")
                print(f"  Faturamento: R$ {projetos_registrados ['faturamento']:.2f}")
                soma_total += projetos_registrados ['faturamento']
            
            print(f"SOMA TOTAL DE FATURAMENTO: R$ {soma_total:.2f}")

    elif opcao == '3':
        
        print("Encerrando o sistema de ideias. Até logo!")

    else:
        
        print("Opção inválida! Por favor, escolha 1, 2 ou 3.")

