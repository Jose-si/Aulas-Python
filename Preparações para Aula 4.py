nota1 = (float(input("Digite sua nota: ")))
nota2 = (float(input("Digite sua nota: ")))

media = (nota1 + nota2) / 2

if media == 10:
    print("Sua nota foi: Excelente")

elif media >= 7.1 and media < 10 :
    print("Você teve um: Desempenho Mediano") 

if media <= 7 and media >= 5:
    print ("Você teve um: Desempenho Ruim")

elif media <= 4:
    print("Sua nota foi: Muito ruim")

