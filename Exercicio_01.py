lin = "===" * 15
print(lin)
# Mensagem de boas vindas do sistema
print("Bem Vindo ao Sistema do Fabrício Gonçalves")
print(lin)
valor_base = float(input("Informe o valor base do plano: R$ "))
idade = int(input("Informe a idade do cliente: "))

print(lin)

valor_mensal = 0
# se a idade for menor que zero, irá exibir uma mensagem de erro.
if idade < 0:
    print(
        "ERRO: A idade informada é inválida! Por favor, informe uma idade igual ou superior a zero."
    )
    valor_mensal = 0
else:
    # Se a idade for maior ou igual que 0 e menor que 19, o valor será de 100% do valor base do plano
    if idade < 19:
        valor_mensal = valor_base * 1
    # Se a idade for maior ou igual que 19 e menor que 29, o valor será de 150% do valor base do plano
    elif idade < 29:
        valor_mensal = valor_base * 1.5
    # Se a idade for maior ou igual que 29 e menor que 39, o valor será de 225% do valor base do plano
    elif idade < 39:
        valor_mensal = valor_base * 2.25
    # Se a idade for maior ou igual que 39 e menor que 49, o valor será de 240% do valor base do plano
    elif idade < 49:
        valor_mensal = valor_base * 2.4
    # Se a idade for maior ou igual que 49 e menor que 59, o valor será de 350% do valor base do plano
    elif idade < 59:
        valor_mensal = valor_base * 3.5
    # Se a idade for maior ou igual que 59, o valor será de 600% do valor base do plano
    else:
        valor_mensal = valor_base * 6

print(f"O valor mensal do plano é de R$:{valor_mensal:.2f}")
print(lin)
