from sim_bfsxdfs.src.classes.no import Status


def algoritmoDFS(origem, matriz, numero_de_nos_livres):
    inicio = matriz[origem[0]][origem[1]]
    inicio.status = Status.VISITADO
    pilha = [inicio]
    caminho = [inicio]

    while pilha:
        if len(caminho) == numero_de_nos_livres:
            return caminho

        atual = pilha[-1]
        for pos in atual.vizinhos:
            vizinho = matriz[pos[0]][pos[1]]
            if vizinho is not None and vizinho.status == Status.NAO_VISITADO:
                vizinho.status = Status.VISITADO
                pilha.append(vizinho)
                caminho.append(vizinho)
                break
        else:
            pilha.pop()  # nenhum vizinho novo: volta

    return caminho  # fim da busca: todos os nós alcançáveis foram ordenados
