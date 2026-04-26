from grafo import Grafo

grafo = Grafo()
grafo.carregar_csv()


def menor_caminho(pessoa):
    return grafo.dijkstra("Guarujá", pessoa.cidade)


def caminho_via_indaiatuba(pessoa):
    c1, d1 = grafo.dijkstra("Guarujá", "Indaiatuba")
    c2, d2 = grafo.dijkstra("Indaiatuba", pessoa.cidade)

    if c1 and c2:
        return c1 + c2[1:], d1 + d2

    return None, None