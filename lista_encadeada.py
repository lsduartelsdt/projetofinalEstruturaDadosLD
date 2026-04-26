class No:
    def __init__(self, pessoa):
        self.pessoa = pessoa
        self.proximo = None


class ListaEncadeada:
    def __init__(self):
        self.head = None

    def inserir(self, pessoa):
        novo = No(pessoa)
        novo.proximo = self.head
        self.head = novo

    def buscar(self, nome):
        atual = self.head
        while atual:
            if atual.pessoa.nome == nome:
                return atual.pessoa
            atual = atual.proximo
        return None

    def contar(self):
        count = 0
        atual = self.head
        while atual:
            count += 1
            atual = atual.proximo
        return count