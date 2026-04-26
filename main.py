import atribuicoes_secretario as sec

# ======================
# SECRETÁRIO
# ======================
while True:
    print("\n--- SECRETÁRIO ---")
    print("1 Inserir")
    print("2 Buscar")
    print("3 Contar")
    print("4 Sair")

    try:
        op = int(input("Opção: "))
    except:
        print("Opção inválida")
        continue

    if op == 1:
        nome = input("Nome: ")
        idade = int(input("Idade: "))
        tel = input("Telefone: ")
        sec.cadastrar(nome, idade, tel)

    elif op == 2:
        nome = input("Nome: ")
        p = sec.buscar(nome)
        if p:
            print(p.nome, p.idade, p.telefone, p.cidade)
        else:
            print("Não encontrado")

    elif op == 3:
        print("Total:", sec.contar())

    elif op == 4:
        break

    else:
        print("Opção inválida")


# ======================
# DIRETOR
# ======================
import atribuicoes_diretor as dir

dir.carregar_da_lista(sec.obter_lista())

while True:
    print("\n--- DIRETOR ---")
    print("1 Buscar pessoa")
    print("2 Menor nome")
    print("3 Maior nome")
    print("4 Editar pessoa")
    print("5 Remover pessoa")
    print("6 Sair")

    try:
        op = int(input("Opção: "))
    except:
        print("Opção inválida")
        continue

    if op == 1:
        nome = input("Nome: ")
        p = dir.buscar(nome)
        if p:
            print(p.nome, p.idade, p.telefone, p.cidade)
        else:
            print("Não encontrado")

    elif op == 2:
        p = dir.menor_nome()
        if p:
            print("Menor nome:", p.nome)

    elif op == 3:
        p = dir.maior_nome()
        if p:
            print("Maior nome:", p.nome)

    elif op == 4:
        nome = input("Nome: ")
        p = dir.editar(nome)
        if not p:
            print("Não encontrado")

    elif op == 5:
        nome = input("Nome: ")
        ok = dir.remover(nome)
        if not ok:
            print("Não encontrado")

    elif op == 6:
        break

    else:
        print("Opção inválida")


# ======================
# ASSISTENTE
# ======================
import atribuicoes_assistente as ass

while True:
    print("\n--- ASSISTENTE ---")
    print("1 Menor caminho até pessoa")
    print("2 Caminho via Indaiatuba")
    print("3 Sair")

    try:
        op = int(input("Opção: "))
    except:
        print("Opção inválida")
        continue

    if op == 1:
        nome = input("Nome: ")
        p = dir.buscar(nome)

        if not p:
            print("Não encontrado")
            continue

        caminho, dist = ass.menor_caminho(p)
        print("Caminho:", caminho)
        print("Distância:", dist)

    elif op == 2:
        nome = input("Nome: ")
        p = dir.buscar(nome)

        if not p:
            print("Não encontrado")
            continue

        caminho, dist = ass.caminho_via_indaiatuba(p)
        print("Caminho:", caminho)
        print("Distância:", dist)

    elif op == 3:
        break

    else:
        print("Opção inválida")


print("\nPrograma finalizado.")