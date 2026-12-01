import time, os, psutil, tracemalloc

from sim_bfsxdfs.src.stage1_abstracao.algDFS import algoritmoDFS
from sim_bfsxdfs.src.stage1_abstracao.algBFS import algoritmoBFS

ALGORITMOS = {"BFS": algoritmoBFS, "DFS": algoritmoDFS}


def definirNos(m, inicio, numero_de_nos_livres, algoritmo="BFS"):
    # Stage 1 - Mapeamento do ambiente com o algoritmo escolhido ("BFS" ou "DFS")
    busca = ALGORITMOS[algoritmo]

    processoS1 = psutil.Process(os.getpid())
    tracemalloc.start()
    inicioProcess = time.process_time()
    inicioTempo = time.time()
    ordem = busca(inicio, m, numero_de_nos_livres)
    fimTempo = time.time()
    fimProcess = time.process_time()
    tempoS1 = fimTempo - inicioTempo
    memoriaS1 = processoS1.memory_info().rss / 1024**2
    men_atual_s1, men_pico_s1 = tracemalloc.get_traced_memory()
    tracemalloc.stop()

    return inicioTempo, fimTempo, memoriaS1, men_atual_s1, m, tempoS1, inicioProcess, fimProcess, men_pico_s1, ordem
