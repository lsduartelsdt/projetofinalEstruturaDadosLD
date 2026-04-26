from lista_encadeada import ListaEncadeada
from pessoa import Pessoa
import random
import csv
import os

lista = ListaEncadeada()


def cidade_aleatoria():
    cidades = []

    try:
        # garante que o arquivo está sendo lido da pasta correta
        caminho = os.path.join(os.path.dirname(__file__), "cidades_vizinhas.csv")

        with open(caminho, newline='', encoding='latin-1') as f:
            reader = csv.reader(f, delimiter=';')  # ← funciona para Excel
            for linha in reader:
                if len(linha) >= 2:
                    cidades.append(linha[0].strip())
                    cidades.append(linha[1].strip())

    except Exception as e:
        print("Erro ao ler CSV:", e)

    if not cidades:
        return "CidadeDesconhecida"

    return random.choice(cidades)


def cadastrar(nome, idade, telefone):
    cidade = cidade_aleatoria()
    pessoa = Pessoa(nome, idade, telefone, cidade)
    lista.inserir(pessoa)


def buscar(nome):
    return lista.buscar(nome)


def contar():
    return lista.contar()


def obter_lista():
    return lista