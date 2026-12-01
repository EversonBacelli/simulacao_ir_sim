from sim_bfsxdfs.src.classes.no import No


def gerarArvore(matriz):
    """Converte a matriz de ocupação (0 = livre, 1 = parede) em uma matriz de nós.

    Requer que No.matriz_binaria já esteja definido: o construtor de No
    o consulta para descobrir os vizinhos livres de cada posição.
    """
    linhas = len(matriz)
    colunas = len(matriz[0])
    ultima_linha = linhas - 1  # usado por No para converter linha/coluna em (x, y) do IR-SIM

    nova_matriz = [[None] * colunas for _ in range(linhas)]
    for i in range(linhas):
        for j in range(colunas):
            if matriz[i][j] != 1:
                nova_matriz[i][j] = No(matriz[i][j], i, j, ultima_linha)

    return nova_matriz
