numero = float(input('Digite um numero: '))

if numero >= 0:
    print("entrou no if 1")

    if numero == 0:
        print("O numero lido foi:",numero)

    else:
        print("O numero foi positivo e diferente de 0") 

else:
    print("Numero negativo")

lista = range(3)

for i in lista:
    print("i")





def encontrar_maior_menor(numero1, numero2, numero3):
    maior = max(numero1, numero2, numero3)
    menor = min(numero1, numero2, numero3)
    return maior, menor

numero1 = float(input("Digite o primeiro número: "))
numero2 = float(input("Digite o segundo número: "))
numero3 = float(input("Digite o terceiro número: "))
    
maior, menor = encontrar_maior_menor(numero1,numero2,numero3)






preco1 = float(input("Digite o preço do primeiro produto: "))
preco2 = float(input("Digite o preço do segundo produto: "))
preco3 = float(input("Digite o preço do terceiro produto: "))

if preco1 < preco2 and preco1 < preco3:
    print("Compre o primeiro produto.")

elif preco2 <preco1 and preco2 < preco3:
    print("Compre o segundo produto.")

elif preco3 < preco1 and preco3 < preco2:
    print("Compre o terceiro produto.")







num1 = float(input("Digite o primeiro valor: "))
num2 = float(input("Digite o segundo valor: "))
num3 = float(input("Digite o terceiro valor: "))

if num3 > num1 and num3 > num2:
    print("O ultimo número é maior.")

elif num2 > num1 and num2 < num3:
    print("O segundo número é o do meio.")

else:
    print("O primeiro é o menor.")  

if num3 == max:
    print("o terceiro numero é o maior.")

elif num1 == min:
    print("o primeiro numero é o menor.")





numero4 = float(input("Digite um número: "))

if numero4 > 0:
    print("O número é positivo.")

elif numero4 < 0:
    print("O número é negativo.")





sexo = str(input("Digite o seu sexo: "))

if sexo == "feminino":
    print("O seu sexo é feminino.")

elif sexo == "masculino":
    print("O seu sexo é masculino.")
     
else:
    print("O seu sexo não é masculino nem faminino, ou seja, não definido.")





vogal = str(input("Digite uma letra: "))

consoante = "bcdfghjklmnpqrstvwxyz"

if vogal == "a":
    print("verdadeiro.")

if vogal == "e":
    print("verdadeiro.")

if vogal == "i":
    print("verdadeiro.")

if vogal == "o":
    print("verdadeiro.")

if vogal == "u":
    print("verdadeiro.")                

if consoante != vogal:
    print("Consoante.")