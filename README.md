# simulacao_ir_sim

Simulação comparativa dos algoritmos de busca **BFS** (busca em largura) e **DFS** (busca em profundidade) aplicados ao deslocamento de um robô móvel em labirintos, usando o simulador de robótica [**IR-SIM**](https://github.com/hanruihua/ir-sim).

O projeto mede o custo computacional de cada algoritmo (tempo e memória) ao mapear o ambiente e levar o robô por uma sequência de objetivos, em mapas de três tamanhos e três níveis de complexidade.

---

## Como funciona

O experimento é dividido em duas etapas:

1. **Estágio 1 – Abstração (`stage1_abstracao`)**
   A matriz de ocupação do labirinto (0 = livre, 1 = parede) é convertida em um grafo de nós (`No`), com vizinhos nas quatro direções. O BFS ou o DFS percorre o grafo a partir do ponto inicial e produz uma lista ordenada com todos os nós livres do mapa.

2. **Estágio 2 – Movimentação (`stage2_movimentacao`)**
   Para cada objetivo do cenário, a lista do estágio 1 é reposicionada para começar na posição atual do robô e percorrida até o objetivo ser alcançado. O robô é movimentado no IR-SIM, e o ponto final de cada trecho vira o ponto inicial do seguinte.

Para cada objetivo, a classe `Estatistica` registra: tempo de processamento e RAM de cada estágio, pico de RAM, número de nós percorridos, tempo de ciclo e RAM total. Ao final, o resultado é impresso em JSON.

---

## Estrutura do repositório

```
simulacao_ir_sim/
├── geradorDeMapa/
│   ├── lab.py                  # gera labirintos com pyamaze e salva como matriz 0/1
│   └── converte.py             # converte uma imagem de labirinto (PNG) em matriz + YAML do IR-SIM
└── sim_bfsxdfs/
    ├── execLAB1.py             # ponto de entrada do experimento
    ├── contexto.py             # define os 9 cenários (mapa, início, nº de nós livres, objetivos)
    └── src/
        ├── classes/
        │   ├── no.py           # nó do grafo (posição, vizinhos, status, pai)
        │   └── estatistica.py  # registro das métricas por objetivo
        ├── stage1_abstracao/
        │   ├── arvore.py       # matriz binária -> matriz de nós
        │   ├── algBFS.py       # ordenação dos nós por BFS
        │   └── algDFS.py       # ordenação dos nós por DFS
        ├── stage2_movimentacao/
        │   ├── deslocamento.py # integração com o IR-SIM (movimento do robô)
        │   └── main.py         # menor caminho entre dois nós
        ├── main/
        │   ├── definirNos.py   # executa o estágio 1 medindo tempo e memória
        │   └── buscarObjetivos.py  # executa o estágio 2 para cada objetivo
        ├── cenarios/           # listas de objetivos por tamanho de mapa
        └── matriz/             # matrizes (.py) e mundos IR-SIM (.yaml) dos mapas
```

---

## Cenários

São 9 cenários: três tamanhos de labirinto × três percentuais de laços (*loop percent*: 15, 30 e 45), que adicionam caminhos alternativos ao labirinto.

| Opção | Mapa  | Laços | Nós livres |
|:-----:|:-----:|:-----:|:----------:|
| 1 | 20×20 | 15% | 204 |
| 2 | 20×20 | 30% | 209 |
| 3 | 20×20 | 45% | 214 |
| 4 | 30×30 | 15% | 461 |
| 5 | 30×30 | 30% | 472 |
| 6 | 30×30 | 45% | 483 |
| 7 | 40×40 | 15% | 815 |
| 8 | 40×40 | 30% | 838 |
| 9 | 40×40 | 45% | 859 |

Em todos os cenários o robô parte da posição `[15, 15]` da matriz e visita uma lista fixa de objetivos (definida em `src/cenarios/`).

---

## Pré-requisitos

- Python 3.8+
- Bibliotecas usadas pelo código:
  - [`ir-sim`](https://github.com/hanruihua/ir-sim) – simulador do robô
  - `numpy`
  - `psutil` – medição de memória do processo
  - `pyamaze` – geração dos labirintos (somente `geradorDeMapa/lab.py`)
  - `Pillow` – conversão de imagem em matriz (somente `geradorDeMapa/converte.py`)

```bash
git clone https://github.com/EversonBacelli/simulacao_ir_sim.git
cd simulacao_ir_sim

python -m venv .venv
source .venv/bin/activate        # Windows: .venv\Scripts\activate

pip install ir-sim numpy psutil pyamaze pillow
```

---

## Como executar

Execute sempre a partir da **raiz do repositório**, para que os imports `sim_bfsxdfs.*` funcionem:

```bash
python -m sim_bfsxdfs.execLAB1
```

### Escolher o cenário e o algoritmo

Em `sim_bfsxdfs/execLAB1.py`:

- **Cenário:** altere o argumento de `definirCenario(1)` para um valor de 1 a 9 (tabela acima).
- **Algoritmo:** o arquivo vem configurado para **BFS**. Para usar **DFS**, comente as linhas do BFS e descomente as linhas do DFS correspondentes (`definirNos(...)` e `varrerMapa(...)`). Em `src/main/definirNos.py`, troque também a chamada `algoritmoBFS(...)` por `algoritmoDFS(...)`.

Uma janela do IR-SIM mostra o robô se movendo. Ao terminar, o programa aguarda uma tecla e imprime em JSON as métricas de cada objetivo (`origem`, `objetivo`, `s1TempoProcess`, `s1RAM`, `s2TempoProcess`, `s2RAM`, `numeroNos`, `tempoCiclo`, `totalRAM` etc.).

---

## Gerando novos mapas

- **A partir do pyamaze:** `geradorDeMapa/lab.py` cria um labirinto de R×C células e o converte em uma matriz de ocupação de (2R+1)×(2C+1). Com o parâmetro `seed`, o mesmo labirinto é reproduzível.
- **A partir de uma imagem:** `geradorDeMapa/converte.py` lê uma imagem de labirinto (pixels pretos = parede) e gera a matriz e o arquivo YAML do mundo do IR-SIM.

Para usar um mapa novo, adicione a matriz em `src/matriz/`, o YAML correspondente, a lista de objetivos em `src/cenarios/` e registre o cenário em `contexto.py`.

---

## Licença

Este repositório ainda não define uma licença.
