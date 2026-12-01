# importações
import json

from sim_bfsxdfs.src.main.definirNos import definirNos
from sim_bfsxdfs.src.classes.no import No
from sim_bfsxdfs.src.classes.estatistica import Estatistica
from sim_bfsxdfs.src.stage1_abstracao.arvore import gerarArvore

from sim_bfsxdfs.src.stage2_movimentacao.deslocamento import definirMapa
from sim_bfsxdfs.src.main.buscarObjetivos import varrerMapa
from sim_bfsxdfs.contexto import definirCenario

# ---- configuração do experimento ----
CENARIO = 1          # 1 a 9 (ver contexto.py)
ALGORITMO = "BFS"    # "BFS" ou "DFS"

# ---- preparação do cenário ----
inicio, numero_de_nos_livres, matriz, goals, diretorio = definirCenario(CENARIO)

No.matriz_binaria = matriz
No.matriz = gerarArvore(matriz)
m = No.matriz
No.retirarVizinhosNulos()

# ---- stage 1 - ordenar os nós ----
(inicioTempo, fimTempo, memoriaS1, men_atual_s1, m, tempoS1,
 inicioProcess, fimProcess, men_pico_s1, ordem) = definirNos(
    m, inicio, numero_de_nos_livres, ALGORITMO
)

# ---- stage 2 - buscar os objetivos ----
definirMapa(diretorio)
varrerMapa(goals, inicio, m, ordem, inicioTempo, fimTempo, men_atual_s1, memoriaS1)

# ---- resultado ----
input('Aperte qualquer tecla para finalizar')
lista_dict = [p.__dict__ for p in Estatistica.resultado]
json_result = json.dumps(lista_dict, ensure_ascii=False, indent=4)
print(json_result)
