def calculaimc():
    peso = float(input("Digite o seu peso: "))
    altura = float(input("Digite sua altura: "))

    imc = peso / altura**2
    imc = round(imc,2)

    print("O IMC é:",imc)

calculaimc()