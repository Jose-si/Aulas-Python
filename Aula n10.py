nome = str(input("Digite o seu nome: "))

cpf = float(input("Digite o seu cpf: "))

renda = float(input("Digite sua renda mensal: "))

if renda >= 10000:
    print("O nível da sua conta é Black.")

elif renda >= 5000 and renda <= 10000:
    print("O nível da sua conta é Gold.")

elif renda <= 3000 and renda >= 2000:
    print("O nível da sua conta é prata.")

elif renda <= 2000:
    print("O nível da sua conta é Bronze.")