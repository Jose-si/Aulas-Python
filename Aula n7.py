filme = ["Titanic","Homem-Aranha","Homem de Ferro"]

opcao = -1

while opcao != 4:
    print("\nOpção 1) Listar filmes \nOpção 2) Adicionar filmes \nOpção 3) Alugar filmes \nOpção 4) Sair")

    try:
        opcao = int(input("Digite sua opção: "))
    except ValueError:
        print("Por favor, digite um número válido!")
        continue


    if opcao == 1:
        for item in (filme):
            print("-",item)

    elif opcao == 2:

        filmeAdd = input("Digite o nome do filme para cadastrar: ").strip()
        filme.append(filmeAdd)
        print(f"Filme cadastrado com sucesso!")

    elif opcao == 3:
        print("\nFilmes disponíveis para aluguel: ")
        for item in (filme):
            print("-",item)
        nomeFilmeEscolhido = str(input("Digite o nome do filme para alugar: "))
        if nomeFilmeEscolhido in filme:
            filme.remove(nomeFilmeEscolhido)
            print(f"Filme '{nomeFilmeEscolhido}' alugado com sucesso! ")
        else:
            print("O filme não está disponível.")


    elif opcao == 4:
        print("Saindo...")

    else:
        print("Opção inválida!")

print("Fim do programa.")    