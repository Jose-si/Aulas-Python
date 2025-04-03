nota = -1

while True:
    nota = float(input("Digite a nota: "))
    if nota >= 0 and nota <= 10:
        break

print("A nota digitada foi:",nota)



frutas = ["A","B","C"]
numeros = range(len(frutas))

for item in numeros:
    print(item + 1, ")",frutas[item])





