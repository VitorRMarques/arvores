lista = [None]

class Arvore:
    def __init__(self, valor):
        self.valor = valor
        self.esq = None
        self.dir = None

    def inserir(self, valor, raiz):
        self.valor = valor
        self.raiz = raiz
        if raiz is None:
            return Arvore(valor)
        if valor < raiz:
            espaco = lista.append(self.esq)
            valor = espaco
        if valor > raiz:
            espaco = lista.append(self.dir)
            valor = espaco

arvore = Arvore(0)

print(arvore)

while True:
    print("Adicionar:")
    n = input("Digite um número: ")
    r = lista[0]
    arvore.inserir(n, r)
    print(arvore)


         






