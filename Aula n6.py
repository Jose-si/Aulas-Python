frutas = ["uva","kiwi","maçã"]
print(frutas[0])

frutas[0] = "uva sem caroço"

print(frutas[0])

frutas = [ ]

frutas.append("uva")

frutas.append("kiwi")

novaFruta = input("Nome = ")

frutas.append(novaFruta)




metro = float(input("Digite a quantidade de metro para ser convertido para centrimetros: "))

centrimetro = metro * 100

print("A quantidade de metros convertido será: ",centrimetro)

raio = float(input("Digite o raio de uma circunferencia: "))

area1 = (raio * 3,14 * 2)
print(area1)


lado1 = (float(input("Digite o tamanho do lado de um quadrado: ")))
lado2 = lado1

area = lado1 * lado2

print("A área do quadrado é:",area)


dinheiroHora = float(input("Digite quanto você ganha por hora: "))

horasT = float(input("Agora, digite a quantidade de horas trabalhadas num mês: "))

salario = dinheiroHora * horasT

print("O seu salário ao final do mês é:",salario)
