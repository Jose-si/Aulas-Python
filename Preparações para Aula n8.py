filmes = []

opcao = -1

while opcao != 3:
    print("\nOpção 1) Listar filmes \nOpção 2) Adicionar filmes \nOpção 3) Sair")

    opcao = input("Digite sua opção: ")

    if opcao == 1:
        for item in len(filmes):
            print("-",item)

    elif opcao == 2:
        filmeadd = int(input("Digite o nome do filme para adicionar: "))
        filmes.append(filmeadd)
        print("Filme cadastrado com sucesso! ")

    elif opcao == 3:
        print("Saindo...")

    break

print("fim")