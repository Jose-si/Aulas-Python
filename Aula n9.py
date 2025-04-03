feira = ["kiwi","uva"]

print(feira[1])

print(feira[0])

feira  = list(("uva","kiwi","maçã"))

tamanho = len(feira)

print(tamanho)

nota1 = 5
soma = 0

for n in nota1:
    soma = soma + n

media  = soma / len(nota1)
media = round(media, 2)

print(media)

notas = ["5","8","10","9"]

contador = 0

for i in range(len(notas)):
    print(notas[i])

    

notas = ["5","8","10"]

menorNota = min(notas)


indicieMenorNota = notas.index(menorNota)  # mostra onde está a menor nota.

notas[0] = 10

for nota in notas:
    print(nota)    



notass = ["6","9","11"]

notass.pop(0) # removendo o elemento 6.
notass.remove(8) # removendo o elemento 8.


for nota in notass:
    print(nota)

notass.sort()    # ordena os elementos da lista em ordem crescente.
notass.sort(reverse = True)    # ordena os elementos da lista em ordem decrescente.

tupla = (1, 2, 3, 4)     # não pode ser alterado com nenhum tipo de comando.

for item in tupla:
    print(item)


livrariaPartage = {"Livro A","Livro B"}

livrariaLuiza = {"Livro A","Livro C"}

if "Livro A" in livrariaPartage:
    print("O livro A está diponível no Partage!!")


livrariaLuiza.add ("Livro D")    # adiciona elementos no conjunto e só funciona com .add

for livro in livrariaLuiza:
    print(livro)


print()


livrariaLuiza.update(["Livro E","Livro R","Livro T"])    # adiciona vários elementos no conjunto.

print()



livrariaLuiza.remove("Livro A")      # remove elementos do conjunto e quebra o código se o elemento não existir.
livrariaLuiza.discard("Livro C")     # remove elementos do cojunto e não quebra se não achar.

for livro in livrariaLuiza:
    print(livro)


print(livrariaLuiza | livrariaPartage)  # união (|),ou seja, soma todos os elementos sem repetição de elementos.

print(livrariaLuiza & livrariaPartage)  # interserção (&),ou seja, imprime somente o que está presente nos dois conjuntos

print(livrariaLuiza - livrariaPartage)  # diferença (-), ou seja, imprime somente o que está presente em apenas um conjunto

print(livrariaLuiza ^ livrariaPartage) # diferença simétrica (^), ou seja, imprime somente o que está presente nos dois conjuntos





dicionario = {"chave1":1, "chave2":4}

valor = dicionario["chave1"]

print(valor)

print(dicionario["chave2"])

print(dicionario.keys())     # imprime as chaves do dicionário.

print(dicionario.values())   # imprime os valores do dicionário.


for chave in dicionario.keys():
    print(chave)

for chave in dicionario.keys():
    print(dicionario[chave])        # forma altenativa para mostrar as chaves do dicionário.





filmes = ["Sem filmes novos."]

opcao = -1

while opcao != 4:
    print("\nOpção 1) Listar filmes \nOpção 2) Adicionar filmes \nOpção 3) Alugar filmes \nOpção 4) Sair")

    try:
        opcao = int(input("Digite sua opção: "))
    except ValueError:
        print("Por favor, digite um número válido!")
        continue

    if opcao == 1:
        for item in filmes:
            print("-",item)

    elif opcao == 2:
        filmeADD = input("Digite o nome do filme para cadastrar: ").strip()
        filmes.append = (filmeADD)
        print("FIlme cadastrado com sucesso !")

    elif opcao == 3:
        print("\nFilmes disponíveis para aluguel: ")

        for item in filmes:
            print("-",item)
        nomefilmeescolhido = str(input("Digite o nome do filme para alugar: "))
        if nomefilmeescolhido in filmes:
            filmes.remove(nomefilmeescolhido)
            print("Filme '{nomefilmeescolhido}' alugado com sucesso !")

        else:
            print("O filme não está disponível para aluguel.")

    elif opcao == 4:
        print("Saindo...")

    else:
        print("Opção inválida.")

print("Fim do programa.")
