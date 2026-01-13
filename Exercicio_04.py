# software de gerenciamento de Contatos Comerciais
print("Seja bem vindo a lista de Contatos do Fabríco Gonçalves")
print()
print()

lista_contatos = []
id_global = 4139583


# função para cadastrar contato
def cadastrar_contato(id):
    print(f"{'MENU CADASTRAR CONTATOS':-^55}")
    print(f"Id do contato: {id_global}")
    nome = input("Informe o nome do contato: ")
    atividade = input("Informe a atividade do contato: ")
    telefone = int(input("Informe o telefone do contato: "))

    contato = {"id": id, "nome": nome, "atividade": atividade, "telefone": telefone}
    lista_contatos.append(contato.copy())


# Função para consultar contato
def consultar_contatos():
    # Enquanto o usuário não escolher a opção 4, o menu consultar contatos deve se repetir.
    while True:
        print(f"{'MENU CONSULTAR CONTATOS':-^55}")
        print("""
  1 - Consultar todos contatos
  2 - Consultar contato por Id
  3 - Consultar contatos por atividade
  4 - Retornar ao menu """)
        opc = input(">>>")
        if opc == "1":
            for contato in lista_contatos:
                for chave in contato:
                    print(f"{chave}: {contato[chave]}")
        # Se Consultar por Id, solicitar ao usuário que informe um id, e apresentar o contato específico com todos os seus dados cadastrados
        elif opc == "2":
            id_informado = int(input("Informe o id a ser buscado: "))
            for contato in lista_contatos:
                if contato["id"] == id_informado:
                    for chave in contato:
                        print(f"{chave}: {contato[chave]}")
        # Se Consultar por atividade, solicitar ao usuário que informe o atividade, e apresentar o(s) contato(s) do atividade com todos os seus dados cadastrados
        elif opc == "3":
            atividade_informado = input("Informe a atividade: ")
            for contato in lista_contatos:
                if contato["atividade"] == atividade_informado:
                    for chave in contato:
                        print(f"{chave}: {contato[chave]}")
        # Se Retornar ao menu, deve-se retornar ao menu principal (return)
        elif opc == "4":
            return
        # Se Entrar com um valor diferente de 1, 2, 3 ou 4, printar “Opção inválida" e repetir a pergunta
        else:
            print("Opção Invalida!")
            continue
        print()


# função para remover contato
def remover_contato():
    while True:
        print(f"{'MENU REMOVER CONTATO':-^55}")
        try:
            id_informado = int(input("Informe o id a ser removido: "))
            contato_encontrado = False

            for contato in lista_contatos:
                if contato["id"] == id_informado:
                    lista_contatos.remove(contato)
                    print("contato removido com sucesso!")
                    contato_encontrado = True
                    break
            if contato_encontrado:
                return
            else:
                print("Id Invalido!Tente Novamente")
        except ValueError:
            print("Entrada Invalida! Digite um número para o id.")
        print()


while True:
    print(f"{'MENU PRINCIPAL':-^55}")
    print("""
1 - Cadastra contato
2 - Consultar contatos
3 - Remover contato
4 - Sair
""")
    opc = input(">>>")
    # Se Cadastrar contato, chamar a função cadastrar_contato(id_ global) e em seguida, incrementar em um id_ global (no menu principal)
    if opc == "1":
        cadastrar_contato(id_global)
        id_global += 1
        print()
    # Se Consultar contato, chamar função consultar_contato ()
    elif opc == "2":
        consultar_contatos()
        print()
    # Se Remover contato, chamar função remover_contato()
    elif opc == "3":
        remover_contato()
        print()
    # Se Encerrar Programa, sair do menu (e com isso acabar a execução do código
    elif opc == "4":
        break
    # Se Entrar com um valor diferente de 1, 2, 3 ou 4, printar “Opção inválida" e repetir a pergunta
    else:
        print("Opção Invalida!")
