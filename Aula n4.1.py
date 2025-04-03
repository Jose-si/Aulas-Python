'''salários até R$ 280,00 (incluindo) : aumento de 20%
• salários entre R$ 280,00 e R$ 700,00 : aumento de 15%
• salários entre R$ 700,00 e R$ 1500,00 : aumento de 10%
• salários de R$ 1500,00 em diante : aumento de 5%
'''

salarioInicial = float(input("Informe o seu salário: "))

print("0 salario antes do reajuste é ",salarioInicial)

if salarioInicial >= 0 and salarioInicial <= 280:    
    percentualAumento = salarioInicial = 20
    valorAumento = salarioInicial * 0.2
    salarioReajustado = salarioInicial + valorAumento
    print("Percentual de aumento aplicado, ",percentualAumento)
    print("O salário após o reajuste é:",salarioReajustado)

if salarioInicial >= 280 and salarioInicial <= 700:
    percentualAumento = salarioInicial = 15
    valorAumento = salarioInicial * 0.15
    salarioReajustado = salarioInicial + valorAumento
    print("Percentual de aumento aplicado,",percentualAumento)

if salarioReajustado == "salarioReajustado":
    print("O salário após o reajuste é:",salarioReajustado)

if salarioInicial >= 700 and salarioInicial <= 1500:
    percentualAumento = salarioInicial = 10
    valorAumento = salarioInicial * 0.1
    salarioReajustado = salarioInicial + valorAumento
    print("Percentual de aumento aplicado,",percentualAumento)

if salarioReajustado == "salarioReajustado":
    print("O salário após o reajuste é:",salarioReajustado)    