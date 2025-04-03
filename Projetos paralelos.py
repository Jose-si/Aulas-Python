Livros = []

opcao = -1

while opcao != 4:
    print("Escolha uma opção abaixo:"
    "\nOpção 1) Livros disponíveis."
    "\nOpção 2) Adicionar novos livros."
    "\nOpção 3) Alugar um livro."
    "\nOpção 4) Sair da livraria.")

    try:
        opcao = int(input("Digite sua opção: "))
    except ValueError:
        print("Digite uma opção válida!!")
        continue


    if opcao == 1:
        if Livros:
            for item in enumerate(Livros, start = 1):
                print(f"Livro {item}")

        else:
            print("Não há livros disponíveis.")

    elif opcao == 2:
        filmeAdd = input("Digite o nome do livro a ser adicionado: ").strip()
        Livros.append(filmeAdd)
        print(f"Livro adicionado com sucesso!")

    elif opcao == 3:
        print("\nLivros disponíveis para aluguel: ")
        for item in (Livros):
            print("-",item)
        nomeLivroEscolhido = str(input("Digite o nome do livro para alugar: "))
        if nomeLivroEscolhido in Livros:
            Livros.remove(nomeLivroEscolhido)
            print(f"livro '{nomeLivroEscolhido}' alugado com sucesso! ")
        else:
            print("O livro não está disponível.")
    
    elif opcao == 4:
        print("Saindo...")

    else:
        print("Opção inválida!")

print("Fim do programa.")