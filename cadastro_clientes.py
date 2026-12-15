clientes = []
opcao = 0
while opcao != 5:
    print("1 - Cadastrar cliente")
    print("2 - Listar clientes")
    print("3 - Buscar cliente")
    print("4 - Remover cliente")
    print("5 - Sair")
    opcao = int(input("Escolha uma opção: "))
    
    if opcao == 1:
        nome = input("Digite o nome do cliente: ")
        clientes.append(nome)
        print(f"Cliente {nome} cadastrado com sucesso!")
    
    elif opcao == 2:
        print("Lista de clientes:")
        for cliente in clientes:
            print(cliente)
    
    elif opcao == 3:
        nome = input("Digite o nome do cliente que deseja buscar: ")
        if nome in clientes:
            print(f"Cliente {nome} encontrado!")
        else:
            print(f"Cliente {nome} não encontrado.")
    
    elif opcao == 4:
        nome = input("Digite o nome do cliente que deseja remover: ")
        if nome in clientes:
            clientes.remove(nome)
            print(f"Cliente {nome} removido com sucesso!")
        else:
            print(f"Cliente {nome} não encontrado.")
    
    elif opcao == 5:
        print("Saindo do programa...")
    
    else:
        print("Opção inválida. Tente novamente.")
