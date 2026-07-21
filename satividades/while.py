opcao = ""

while opcao != "3":
    print("\n=== SISTEMA DA STARTUP ===")
    print("1 - Cadastrar Produto")
    print("2 - Ver Relatório")
    print("3 - Sair do Sistema")

    opcao = input("Escolha uma opção: ")

    if opcao == "1":
        print("Direcionando para a área de cadastro...")
    elif opcao == "2":
        print("Carregando o relatório de desempenho...")
    elif opcao == "3":
        print("Saindo do sistema... Até logo!")
    else:
        print("Opção inválida! Tente novamente.")