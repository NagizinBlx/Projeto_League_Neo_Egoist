def cadastrar_pessoa(lista):
    nome = input("Digite o nome: ")
    lista.append(nome)
    print(f"{nome} cadastrado com sucesso!\n")

def listar_pessoas(lista):
    if len(lista) == 0:
        print("Nenhuma pessoa cadastrada.\n")
    else:
        print("\n--- Lista de pessoas ---")
        for i, pessoa in enumerate(lista):
            print(f"{i+1}. {pessoa}")
        print()

def excluir_pessoa(lista):
    listar_pessoas(lista)
    if len(lista) > 0:
        nome = input("Qual pessoa deseja remover: ")
        if nome in lista:
            lista.remove(nome)
            print(f"{nome} removido com sucesso!\n")
        else:
            print("Pessoa não encontrada.\n")

print("Bem-vindo à Easy Agenda!\n")
contatos = []

while True: 
    opcao = input(
        "O que deseja fazer?\n"
        "[1] Cadastrar pessoa\n"
        "[2] Listar pessoas\n"
        "[3] Excluir pessoa\n"
        "[0] Sair\n"
        "Escolha: "
    )

    if opcao == "1":
        cadastrar_pessoa(contatos)
    elif opcao == "2":
        listar_pessoas(contatos)
    elif opcao == "3":
        excluir_pessoa(contatos)
    elif opcao == "0":
        print("Saindo... até logo!")
        break  
    else:
        print("Opção inválida.\n")

