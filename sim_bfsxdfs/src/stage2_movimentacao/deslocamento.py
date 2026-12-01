import irsim
from sim_bfsxdfs.src.stage2_movimentacao.main import menorCaminho
from sim_bfsxdfs.src.classes.no import Status

env = None


def definirMapa(diretorio):
    global env
    endereco_mapa = '/sim_bfsxdfs/src/matriz/' + diretorio
    env = irsim.make(endereco_mapa)


def remontarLista(pontoInicial, lista):
    """Gira a lista para que o nó de pontoInicial fique na frente."""
    for i, no in enumerate(lista):
        if no.posicao == pontoInicial:
            return lista[i:] + lista[:i]
    raise ValueError(f"Ponto inicial {pontoInicial} não está na lista de nós ordenados")


def motionRobot(objetivo, ordem, inicio, m):
    definirObjetivo(objetivo, m)

    lista = remontarLista(inicio, ordem)
    movimentacaoIR_SIM(m[inicio[0]][inicio[1]])

    nos = []
    while lista:
        atual = lista[0]
        resp, nos = validarObjetivo(atual, objetivo, nos)
        if resp:
            return nos
        if len(lista) < 2:
            break  # fim da lista sem alcançar o objetivo

        proximo = lista[1]
        caminho, m = menorCaminho(atual.posicao, proximo.posicao, m)
        topo = caminho.pop()
        for no in caminho:
            resp, nos = validarObjetivo(no, objetivo, nos)
            if resp:
                return nos
            movimentacaoIR_SIM(no)
            nos.append(no)

        lista.pop(0)
        for item in nos:
            item.status = Status.NAO_VISITADO
            item.pai = None
        topo.status = Status.NAO_VISITADO
        topo.pai = None

    raise RuntimeError(f"Objetivo {objetivo} não encontrado na lista de nós ordenados")


def definirObjetivo(objetivo, m):
    equivalente = m[objetivo[0]][objetivo[1]].equivalente
    env.robot.set_goal([equivalente[0], equivalente[1], 0])
    env.step()
    env.render(figure_kwargs={'dpi': 100})


def movimentacaoIR_SIM(no):
    posicao = no.equivalente
    env.robot._state[0] = posicao[0]
    env.robot._state[1] = posicao[1]
    env.robot._state[2] = 0
    env.step()
    env.render(figure_kwargs={'dpi': 100})


def validarObjetivo(atual, obj, nos):
    if atual.posicao[0] == obj[0] and atual.posicao[1] == obj[1]:
        movimentacaoIR_SIM(atual)
        print("Objetivo Alcançado: ", end=' ')
        print(atual.posicao)
        nos.append(atual)
        return True, nos
    return False, nos
