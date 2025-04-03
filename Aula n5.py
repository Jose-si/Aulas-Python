numero1 = float(input("Digite sua nota: "))
numero2 = float(input("Digite outra nota: "))

media = (numero1 + numero2) / 2

if media <7:
    print("reprovado.")

elif media >= 7 and media > 10:
    print("Aprovado.")

elif media == 10:
    print("Aprovado com distinção.")



true = "true"

print(true)
print(not true)


false ="falso"

print(false)
print(not false)



float(input("Digite um número entre 1 e 7: "))

dia1 = "domingo"

if dia1 == 1:
    print("O primeiro dia da semana é número 1, domingo.")

dia2 = "segunda"


if dia2 == 2:
    print("O segundo dia da semana é o número 2, segunda.")

dia3 = "terça"

if dia3 == 3:
    print("O terceiro dia da semana é o número 3, terça.")

dia4 = "quarta"

if dia4 == 4:
    print("O quarto dia da semana é o número 4, quarta.")

dia5 = "quinta"

if dia5 == 5:
    print("O quinto dia da semana é o número 5, quinta.")

dia6 = "sexta" 

if dia6 == 6:
    print("O sexto dia da semana é o número 6, sexta.")

dia7 = "sábado" 


if dia7 == 7:
    print("O sétimo dia da semana é o número 7, sábado.")






nome = str(input("Digite o seu nome: "))
str(input("você estuda? "))
str(input("Que legal, o que você estuda? "))
turno = str(input("Em que turno você estuda? "))


if turno == "manhã":
    print("Então, Bom Dia!!")

elif turno == "tarde":
    print("Então, Boa Tarde!!")

elif turno == "noite":
    print("Então, Boa Noite!!")

elif turno == "0":
    print("Valor inválido.")





ano = int(input("Digite um ano: "))

if (ano % 4 == 0 and ano %100 != 0):
    print("O ano é Bissexto.")

else:
    print("O ano não é bissexto.")




dia = float(input("Digite o dia: "))
mes = float(input("Digite o número do mês: "))
ano1 = float(input("Digite o ano: "))
print(dia,"/",mes,"/",ano)


numero = float(input("Digite um número: "))

centenas = numero // 100
dezenas = (numero % 100) // 10
unidades = numero % 10

print(centenas,"centena.")
print(dezenas,"dezenas.")
print(unidades,"unidades")


f = float(input("Digite a quantidade de graus Farenheith para converter em Celsius: "))

c = 5 * ((f - 32) / 9 )

print(round(c))



