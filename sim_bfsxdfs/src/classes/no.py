from enum import Enum


class Status(Enum):
    NAO_VISITADO = 1
    VISITADO = 2
    BLOQUEADO = 3


class No:
    matriz_binaria = []  # matriz 0/1 do cenário atual: definir ANTES de criar nós
    matriz = []          # matriz de nós do cenário atual
    NOS = []

    def __init__(self, valor, linha, coluna, tamanho):
        if valor == 1:
            raise ValueError("Não é possível criar um nó em um obstáculo")

        self.valor = valor
        self.vizinhos = self.incluirVizinhos(linha, coluna)
        self.status = Status.NAO_VISITADO
        self.posicao = [linha, coluna]
        self.pai = None
        self.equivalente = [coluna, tamanho - linha]  # (x, y) do IR-SIM, com y invertido
        self.visitas = 0
        No.NOS.append(self)

    def incluirVizinhos(self, linha, coluna):
        # Ordem fixa: define a ordem de exploração de BFS/DFS
        # (baixo, cima, esquerda, direita)
        candidatos = [
            (linha + 1, coluna),
            (linha - 1, coluna),
            (linha, coluna - 1),
            (linha, coluna + 1),
        ]
        # Pressupõe borda de parede: não há checagem de limites
        return [[l, c] for l, c in candidatos if No.matriz_binaria[l][c] != 1]

    @staticmethod
    def retirarVizinhosNulos():
        for linha in No.matriz:
            for no in linha:
                if no is not None:
                    no.vizinhos = [
                        p for p in no.vizinhos if No.matriz[p[0]][p[1]] is not None
                    ]

    @staticmethod
    def resetMatriz(m):
        for linha in m:
            for no in linha:
                if no is not None:
