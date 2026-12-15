produtos = []
opcao = 0   
while opcao != 5:
    print("1 - Cadastrar produto")
    print("2 - Listar produtos")
    print("3 - Buscar produto")
    print("4 - Remover produto")
    print("5 - Sair")
    opcao = int(input("Escolha uma opção: "))
    
    if opcao == 1:
        nome = input("Digite o nome do produto: ")
        produtos.append(nome)
        print(f"Produto {nome} cadastrado com sucesso!")
    
    elif opcao == 2:
        print("Lista de produtos:")
        for produto in produtos:
            print(produto)
    
    elif opcao == 3:
        nome = input("Digite o nome do produto que deseja buscar: ")
        if nome in produtos:
            print(f"Produto {nome} encontrado!")
        else:
            print(f"Produto {nome} não encontrado.")
    
    elif opcao == 4:
        nome = input("Digite o nome do produto que deseja remover: ")
        if nome in produtos:
            produtos.remove(nome)
            print(f"Produto {nome} removido com sucesso!")
        else:
            print(f"Produto {nome} não encontrado.")
    
    elif opcao == 5:
        print("Saindo do programa...")
    
    else:
        print("Opção inválida. Tente novamente.")
