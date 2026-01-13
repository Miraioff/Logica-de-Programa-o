lin = "===" * 15

print(lin)
# mensagem de boas vindas
print("Seja Bem Vindo a Pizzaria do Fabrício Gonçalves!")
print(lin)
print("""
+------------------------------------------------+ 
| Tamanho | Pizza Salgada (PS) | Pizza Doce (PD) |
|---------|--------------------|-----------------|
|    P    | R$ 30,00           | R$ 34,00        |
|    M    | R$ 45,00           | R$ 48,00        |
|    G    | R$ 60,00           | R$ 66,00        |
+------------------------------------------------+
""")
print(lin)
valor_total = 0
valor = 0
# laço principal
while True:
    # Valida a entrada do sabor
    while True:
        # Só permite que o programa continue caso seja informado um dos tamanhos disponives
        sabor = str(input("Informe o sabor desejado (PS/PD): ")).strip().upper()
        if sabor == "PS" or sabor == "PD":
            break
        else:
            print("Sabor Inválido. Tente novamente!")
            continue
    print(lin)

    while True:
        tamanho = str(input("Informe o tamanho desejado (P/M/G): ")).strip().upper()
        # valida se o tamanho escolido está disponivel
        if tamanho == "P" or tamanho == "M" or tamanho == "G":
            break
        else:
            print("Tamanho Invalido. Tente novamente!")
            continue
    print(lin)

    # verifica o sabor escolhido
    if sabor == "PS":
        if tamanho == "P":
            valor = 30.00
        elif tamanho == "M":
            valor = 45.00
        else:
            valor = 60.00
    elif sabor == "PD":
        if tamanho == "P":
            valor = 34.00
        elif tamanho == "M":
            valor = 48.00
        else:
            valor = 66.00
    # Soma os valores de cada pedido e guarda na variável valor_total
    valor_total += valor

    print(
        f"Você pediu {'Pizza Salgada' if sabor == 'PS' else 'Pizza Doce'} no tamanho {tamanho}: R$ {valor:.2f}"
    )
    # Verifica se o usuário quer pedir mais alguma coisa
    # Se não quiser o programa se encerra e mostra o valor total a ser pago
    while True:
        fim = str(input("Deseja mais alguma coisa? (S/N): ")).strip().upper()
        if fim == "N":
            break
        elif fim == "S":
            break
        else:
            print("Opção inválida. Por favor, digite S para 'Sim' ou N para 'Não'.")
    if fim == "N":
        break


print(lin)
print(f"O valor total a ser pago: R$ {valor_total:.2f}")
print(lin)
