from collections import deque


def menorCaminho(pInicio, pDestino, m):
    """Menor caminho (em nº de passos) entre dois nós, por busca em largura.

    Não usa nem altera status/pai dos nós: o estado de "anterior" é local,
    então não sobra resíduo entre chamadas. Devolve (caminho, m), com o caminho
    indo do nó inicial ao destino, ambos incluídos.
    """
    inicio = m[pInicio[0]][pInicio[1]]
    destino = m[pDestino[0]][pDestino[1]]

    anterior = {inicio: None}
    fila = deque([inicio])

    while fila:
        no = fila.popleft()
        if no is destino:
            caminho = []
            while no is not None:
                caminho.append(no)
                no = anterior[no]
            caminho.reverse()
            return caminho, m

        for pos in no.vizinhos:
            vizinho = m[pos[0]][pos[1]]
            if vizinho is not None and vizinho not in anterior:
                anterior[vizinho] = no
                fila.append(vizinho)

    raise ValueError(f"Não há caminho entre {pInicio} e {pDestino}")
