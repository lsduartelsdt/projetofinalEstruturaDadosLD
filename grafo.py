import csv
import heapq
import os

class Grafo:
    def __init__(self):
        self.adj = {}

    def adicionar_aresta(self, c1, c2, dist):
        self.adj.setdefault(c1, []).append((c2, dist))
        self.adj.setdefault(c2, []).append((c1, dist))

    def carregar_csv(self):
        caminho = os.path.join(os.path.dirname(__file__), "cidades_vizinhas.csv")

        with open(caminho, encoding="latin-1") as f:
            reader = csv.reader(f, delimiter=';')
            for linha in reader:
                if len(linha) >= 3:
                    c1, c2, d = linha[0], linha[1], float(linha[2])
                    self.adicionar_aresta(c1, c2, d)

    def dijkstra(self, origem, destino):
        fila = [(0, origem, [])]
        visitados = set()

        while fila:
            dist, atual, caminho = heapq.heappop(fila)

            if atual in visitados:
                continue

            caminho = caminho + [atual]
            visitados.add(atual)

            if atual == destino:
                return caminho, dist

            for vizinho, peso in self.adj.get(atual, []):
                heapq.heappush(fila, (dist + peso, vizinho, caminho))

        return None, float("inf")