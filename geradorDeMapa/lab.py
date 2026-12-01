"""
Gera labirintos com o pyamaze e os salva como matriz de ocupação (0 = livre, 1 = parede).

Uma grade de R x C células vira uma matriz de (2R+1) x (2C+1):
  - posições (ímpar, ímpar)  -> células do labirinto
  - posições entre células   -> passagens (0) ou paredes (1)
  - borda externa            -> sempre parede

Mapeamento de coordenadas:
  célula pyamaze (r, c), 1-indexada  ->  matriz[2r-1][2c-1]
"""

import random

import numpy as np
from pyamaze import maze


def gerar_labirinto(rows, cols, loop_percent=15, seed=None):
    """Cria o labirinto com pyamaze. Com `seed`, o mesmo labirinto é gerado sempre."""
    if seed is not None:
        random.seed(seed)  # o pyamaze usa o módulo random internamente
    m = maze(rows, cols)
    m.CreateMaze(loopPercent=loop_percent)
    return m


def maze_para_matriz(m):
    """Converte o maze_map do pyamaze em matriz numpy de 0/1."""
    rows, cols = m.rows, m.cols
    matriz = np.ones((2 * rows + 1, 2 * cols + 1), dtype=np.uint8)

    for (r, c), paredes in m.maze_map.items():
        i, j = 2 * r - 1, 2 * c - 1
        matriz[i, j] = 0                 # a própria célula
        if paredes["E"]:
            matriz[i, j + 1] = 0         # passagem para leste
        if paredes["S"]:
            matriz[i + 1, j] = 0         # passagem para sul
        # N e W não precisam: já são cobertos pelo E/S da célula vizinha

    return matriz


def celula_para_matriz(r, c):
    """Converte uma célula do pyamaze (1-indexada) para o índice na matriz."""
    return 2 * r - 1, 2 * c - 1


def salvar_matriz(matriz, rows, cols, loop_percent, seed=None, pasta="."):
    """Salva a matriz com nome derivado dos parâmetros, ex.: matriz_4x4_loop15_seed42.txt"""
    sufixo_seed = f"_seed{seed}" if seed is not None else ""
    nome = f"{pasta}/matriz_{rows}x{cols}_loop{loop_percent}{sufixo_seed}.txt"
    np.savetxt(nome, matriz, fmt="%d")
    return nome


if __name__ == "__main__":
    # ---- Parâmetros ----
    ROWS, COLS = 4, 4        # pode alterar para 50x50
    LOOP_PERCENT = 15
    SEED = 42                # None = labirinto diferente a cada execução
    MOSTRAR_JANELA = True    # False para rodar em lote sem abrir a janela

    m = gerar_labirinto(ROWS, COLS, LOOP_PERCENT, SEED)
    matriz = maze_para_matriz(m)
    arquivo = salvar_matriz(matriz, ROWS, COLS, LOOP_PERCENT, SEED)

    print(f"Labirinto {ROWS}x{COLS} -> matriz {matriz.shape[0]}x{matriz.shape[1]} salva em {arquivo}")
    print(f"Início (pyamaze {ROWS, COLS}) -> matriz {celula_para_matriz(ROWS, COLS)}")
    print(f"Objetivo (pyamaze (1, 1))   -> matriz {celula_para_matriz(1, 1)}")
    for linha in matriz:
        print(" ".join(map(str, linha)))

    # Para carregar depois:
    # matriz = np.loadtxt(arquivo, dtype=int)

    if MOSTRAR_JANELA:
        m.run()
