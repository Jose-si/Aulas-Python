feira = ["uva","kiwi","maçã"]

for item in feira:
    print("item da feira")
    print(item)

print("Fim")


for i in range(len(feira)):
    print(i + 1, "item da feira",feira[i])


filme =["Titanic", "Lagoa Azul", "Homem da Máscara de Ferro", "O Máskara"]

opcao1 = 5

while opcao1 < 10 and opcao1 > 0:
    print("Opção 1: listar Filmes.")
    print("Opção 2: Devolver Filme.")
    print("Opção 3: Alugar Filme.")
    print("Opção 4: Sair.")


    opcao = int(input("Digite uma opção: "))
    print("Opção lida",opcao)


    if opcao == 1:

        for i in range(len(filme)):
            print(i + 1 , "filme", filme[i])

    elif opcao == 2:
        filmeDevolvido = input("Digite o nome do filme devolvido: ")
        filme.append(filmeDevolvido)


    elif opcao ==3:
        print("Filmes disponiveis: ")
        for i in range(len(filme)):
            print(i + 1,"Filme",filme[i])

            numeroFilmeEscolhido = int(input("Digite o número do filme: "))
            filme.pop(numeroFilmeEscolhido)
            print("Filme alugado com sucesso.")

print("Fim do programa.")

