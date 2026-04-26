from arvore_binaria import ArvoreBinaria

arvore = ArvoreBinaria()


def carregar_da_lista(lista):
    atual = lista.head
    while atual:
        arvore.inserir(atual.pessoa)
        atual = atual.proximo


def buscar(nome):
    return arvore.buscar(nome)


def menor_nome():
    return arvore.menor()


def maior_nome():
    return arvore.maior()


def editar(nome):
    pessoa = arvore.buscar(nome)

    if not pessoa:
        return None

    print("\nPessoa encontrada:")
    print(pessoa.nome, pessoa.idade, pessoa.telefone, pessoa.cidade)

    print("\nO que deseja alterar?")
    print("1 - Nome")
    print("2 - Idade")
    print("3 - Telefone")

    op = input("Opção: ")

    if op == "1":
        pessoa.nome = input("Novo nome: ")

    elif op == "2":
        pessoa.idade = input("Nova idade: ")

    elif op == "3":
        pessoa.telefone = input("Novo telefone: ")

    return pessoa


def remover(nome):
    pessoa = arvore.buscar(nome)

    if not pessoa:
        return False

    print("\nPessoa encontrada:")
    print(pessoa.nome, pessoa.idade, pessoa.telefone, pessoa.cidade)

    conf = input("Deseja remover? (S/N): ")

    if conf.upper() == "S":
        pessoa.nome = "[REMOVIDO]"
        return True

    return False