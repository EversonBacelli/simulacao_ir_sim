import time, os, psutil, tracemalloc, copy

from sim_bfsxdfs.src.classes.no import No
from sim_bfsxdfs.src.stage2_movimentacao.deslocamento import motionRobot
from sim_bfsxdfs.src.classes.estatistica import Estatistica


def varrerMapa(goals, inicio, m, ordem, inicioS1, fimS1, men_atual_s1, memoriaS1):
    tempoS1 = fimS1 - inicioS1

    for objetivo in goals:
        m = No.resetMatriz(m)

        # Sem efeito se o tracemalloc já estiver ativo: o pico acumula entre objetivos
        tracemalloc.start()
        inicioS2 = time.time()

        nos = motionRobot(objetivo, copy.deepcopy(ordem), inicio, m)
        inicio = objetivo

        fimS2 = time.time()
        men_atual_s2, men_pico_s2 = tracemalloc.get_traced_memory()  # bytes

        tempoS2 = fimS2 - inicioS2
        tempoCiclo = fimS2 - inicioS1        # acumulado desde o início do estágio 1
        totalRAM = men_atual_s1 + men_atual_s2

        # s1RAM está em MB (RSS); s1RAMPico recebe a memória atual em bytes; s2* estão em bytes
        Estatistica(nos[0], nos[-1], tempoS1, memoriaS1, men_atual_s1,
                    tempoS2, men_atual_s2, men_pico_s2,
                    len(nos), tempoCiclo, totalRAM)
