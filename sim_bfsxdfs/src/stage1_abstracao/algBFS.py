from sim_bfsxdfs.src.classes.no import Status


def algoritmoBFS(pInicio, matriz, numero_de_nos_livres):
    inicio = matriz[pInicio[0]][pInicio[1]]
    caminho = [inicio]
    nivel = [inicio]

    while nivel:
        proximo = []
        for no in nivel:
            if len(caminho) == numero_de_nos_livres:
                return caminho
            if no.status == Status.NAO_VISITADO:
                for pos in no.vizinhos:
                    vizinho = matriz[pos[0]][pos[1]]
                    if vizinho is not None and no.pai != vizinho and vizinho.pai is None:
                        vizinho.pai = no
                        caminho.append(vizinho)
                        proximo.append(vizinho)
                no.status = Status.VISITADO
        nivel = proximo

    return caminho  # fim da busca: todos os nós alcançáveis foram ordenados
