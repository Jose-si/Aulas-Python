numero = float(input("Digite uma nota entre 1 e 10: "))

if numero <1 and numero > 10:
    print("Digite o valor entre os números abestado! ")

elif numero >= 1 and numero <= 10:
    print("O número foi digitado corretamente e o seu número é:",numero)



usuario = input("Digite o nome do usuário: ")

senha = str(input("Digite sua senha: "))

if senha == usuario:
    print("A senha não pode ser a mesma que o nome de usuário.")

if senha != usuario:
    print("Bem-vindo,",usuario)




nome = input("Digite o seu nome: ")

idade = float(input("Digite sua idade: "))

salario = float(input("Digite o seu salário: "))

sexo = input("Digite o seu sexo: ")

estadoCivil = input("Digite o seu estado civil: ")

if len(nome) < 3:
    print("O nome é muito curto para ser salvo.")



elif len(nome) > 3:
    print("O seu nome é:",nome)

if idade <= -1 and idade >= 151:
    print("A sua idade está inválida.")

elif idade >= 0 and idade <= 150:
    print("A sua idade é:",idade)

if salario <= 0:
    print("O seu salário está inválido.")

elif salario >= 0:
    print("O seu salário é: ",salario)



if sexo == "masculino":
    print("O seu sexo é Masculino.")

elif sexo == "feminino":
    print("O seu sexo é Feminino.")

else:
    print("O seu sexo não foi definido.")



if estadoCivil == "s":
    print("O seu estado civil é: Solteiro(a)")

elif estadoCivil == "c":
    print("O seu estado civil é: Casado(a)")

elif estadoCivil == "v":
    print("O seu estado civil é: Viúvo(a)")

elif estadoCivil =="d":
    print("O seu estado civil é: Divorciado(a)")


