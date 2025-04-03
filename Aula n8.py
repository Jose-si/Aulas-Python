#resolução de questões com python

sexo = input("Digite o seu sexo: ")

if sexo in "Mm" or sexo in "Masculinomasculino":
    print("Homem.")

elif sexo in "Ff" or sexo in "Femininofeminino":
    print("Mulher.")

else:
    print("Sexo inválido.")






nome = input("Digite o seu nome: ")

palavroes = "porraburromacacodesgraçavadiaputa"

if nome in palavroes:
    print("Esse nome não pode ser utilizado.")

else:
    print("Bem-vindo",nome,"!")





sexoo = input("Digite o seu sexo: ")

altura = float(input("Digite sua altura: "))

if sexoo in "Hh":
    imc = (72.7*altura) - 58

elif sexoo in "mm":
    imc = (62.1*altura) - 44.7

else:
    print("Opção inválida.")

print("O seu imc é:",imc) 







#limite de pesca : 50kg
#multa: 4 reais por kg excedente


pescakg = float(input("Digite quantos kg foram pescados: "))
limitepesca = 50
multaPorKGexcdente = 4

if pescakg > 50:
    excedente = pescakg - limitepesca

    multa = excedente * multaPorKGexcdente

    print("Excdente",excedente)

    print("multa",multa)





valorHora = float(input("Digite o valor da hora: "))

quantidadeHoras = float(input("Digite a quantidade de horas trabalhadas:" ))

salarioBruto = valorHora * quantidadeHoras

descontoINSS = salarioBruto * 0.08
descontoIR = salarioBruto * 0.11
descontoSindicato = salarioBruto * 0.05


totalDesconto = descontoINSS + descontoIR + descontoSindicato
salarioLiquido = salarioBruto 







nota = -1

while nota < 0 or nota > 10:
    nota = float(input("Digite a nota: "))

print("A nota digitada foi:",nota)




    