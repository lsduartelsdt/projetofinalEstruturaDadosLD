class NoArvore:
    def __init__(self, pessoa):
        self.pessoa = pessoa
        self.esq = None
        self.dir = None


class ArvoreBinaria:
    def __init__(self):
        self.raiz = None

    def inserir(self, pessoa):
        if self.raiz is None:
            self.raiz = NoArvore(pessoa)
        else:
            self._inserir(self.raiz, pessoa)

    def _inserir(self, no, pessoa):
        if pessoa.nome < no.pessoa.nome:
            if no.esq is None:
                no.esq = NoArvore(pessoa)
            else:
                self._inserir(no.esq, pessoa)
        else:
            if no.dir is None:
                no.dir = NoArvore(pessoa)
            else:
                self._inserir(no.dir, pessoa)

    def buscar(self, nome):
        return self._buscar(self.raiz, nome)

    def _buscar(self, no, nome):
        if no is None:
            return None

        if nome == no.pessoa.nome:
            return no.pessoa

        if nome < no.pessoa.nome:
            return self._buscar(no.esq, nome)
        else:
            return self._buscar(no.dir, nome)

    def menor(self):
        atual = self.raiz
        while atual and atual.esq:
            atual = atual.esq
        return atual.pessoa if atual else None

    def maior(self):
        atual = self.raiz
        while atual and atual.dir:
            atual = atual.dir
        return atual.pessoa if atual else None