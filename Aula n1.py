nota1 = float(input("Digite a sua nota: "))
nota2 = float(input("Digite a sua nota: "))

print("a soma das notas é :",(nota1 + nota2))
print("a subtraçã das notas é: ",(nota1 - nota2))
print("a multipliação das notas é:",(nota1 * nota2))
print("a divisão as notas é: ",(nota1 / nota2))

operando1 = 10

antecessor = operando1 - 1

sucessor = operando1 + 1

print("O numero atecessor ao operando1 é:",antecessor)
print("O numero scessor ao operando1 é :",sucessor)
print("O dobro dovalor do operando1 é:",(operando1 * 2))
print("O triplo d valor do operando1 é :",(operando1 * 3))
print("A metade d valor do operando1 é: ",(operando1 / 2))


nota3 = float(input("A sua primeira nota é: "))
nota4 = float(input("A sua segunda nota é: "))
nota5 = float(input("A sua terceira nota é: "))

media_aritmetica = (nota3 + nota4 + nota5) /3

print(round("A sua média foi: ",media_aritmetica))

produto1 = float(input("o produto custa: "))
produtoComDesconto10 = (produto1 * 0.9)
produtoComDesconto20 = (produto1 * 0.8)
produtoComDesconto50 = (produto1 * 0.5)

print("O produto com 10 por cento de desconto foi: ",produtoComDesconto10)
print("O produto com 20 por cento de desconto foi: ",produtoComDesconto20)
print("O produto com 50 por cento de desconto foi: ",produtoComDesconto50)

salario = float(input("Digite o seu salario: "))
print("O seu salaio sem ajuste é:",salario)

salarioComAjuste10 = (salario * 1.1)

print("O salario om ajuste da inflação é:",salarioComAjuste10)

valor = 1

print(valor % 2 == 1)
print(valor % 2 == 0)