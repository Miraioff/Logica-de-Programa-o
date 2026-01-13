# sistemas de vendas
# Função para a escolha do tipo de madeira
def escolha_tipo():
    while True:
        # menu de tipos de madeiras
        print("""
PIN - Tora de Pinho R$ 150,40
PER - Tora de Peroba R$ 160,20
MOG - Tora de Mogno R$ 190,90
IPE - Tora de Ipê R$ 210,10
IMB - Tora de Imbuia R$ 220,70
        """)
        print()
        tipo = str(input("Escolha o tipo de madeira desejado: ")).upper()
        # verifica se o tipo escolhido é válido, caso não seja a pergunta é repitida.
        if tipo not in ("PIN", "PER", "MOG", "IPE", "IMB"):
            print("Modelo Inválido.Tente Novamente!")
            continue
        # verifica o tipo de madeira e retorna o valor do m³
        elif tipo == "PIN":
            return 150.40
        elif tipo == "PER":
            return 160.20
        elif tipo == "MOG":
            return 190.90
        elif tipo == "IPE":
            return 210.10
        elif tipo == "IMB":
            return 220.70


# função para escolha da quantidade de toras
def qtd_toras():
    while True:
        # try/except verifica se a resposta do usuário é um valor númerico
        try:
            num = int(input("Informe a quantidade de toras(m³): "))
        except ValueError:
            print("O valor informado deve ser númerico.")
            print()
            continue
        # Se a quantidade (em m³) de toras for menor que 100 não há desconto na venda
        if num < 100:
            desconto_taxa = 0.00
        # Se a quantidade (em m³) de toras for igual ou maior que 100 e menor que 500, o desconto será de 4%
        elif num >= 100 and num < 500:
            desconto_taxa = 0.04
        # Se a quantidade (em m³) de toras for igual ou maior que 500 e menor que 1000, o desconto será de 9%
        elif num >= 500 and num < 1000:
            desconto_taxa = 0.09
        # Se a quantidade (em m³) de toras for igual ou maior que 1000 e menor ou igual que 2000, o desconto será de 16%
        elif num >= 1000 and num <= 2000:
            desconto_taxa = 0.16
        # Se a quantidade (em m³) de toras for maior que 2000, não é aceito pedidos com essa quantidade de toras
        else:
            print("Não é aceito pedidos acima de 2000 toras.")
            continue
        return num, desconto_taxa


def transporte():
    while True:
        # menu de adicional de frete
        print("""
1 - Transporte Rodoviário R$ 1000,00
2 - Transporte Ferroviário R$ 2000,00
3 - Transporte Hidroviário R$ 2500,00
         """)
        transporte = str(input("Escolha uma das opção de Trasnporte: "))
        if transporte not in ("1", "2", "3"):
            print("Opção Invalida! Tente uma das opções acima.")
            continue
        elif transporte == "1":
            return 1000
        elif transporte == "2":
            return 2000
        elif transporte == "3":
            return 2500


# mensagem de boas vindas

print("Bem Vindo a Madeireira do Lenhador Fabrício Gonçalves")

# chamando as funções
valor_toras = escolha_tipo()
print()
qtd_toras_m3, taxa_desconto = qtd_toras()
print()
valor_transporte = transporte()
print()
sub_total = valor_toras * qtd_toras_m3
valor_desconto = sub_total * (1 - taxa_desconto)
total = valor_desconto + valor_transporte
print(f"O valor total a ser pago é R${total:.2f}")
