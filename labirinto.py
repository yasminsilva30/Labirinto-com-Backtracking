# função principal que resolve o labirinto
def resolver_labirinto(labirinto):
    n = len(labirinto)

    # cria matriz para guardar o caminho da solução
    solucao = [[0 for _ in range(n)] for _ in range(n)]

    if resolver_recursivo(labirinto, 0, 0, solucao):
        imprimir(solucao)
    else:
        print("Não existe caminho.")


# Função recursiva com Backtracking
def resolver_recursivo(labirinto, x, y, solucao):

    n = len(labirinto)

    # CONDIÇÃO DE PARADA:
    # chegou no destino (canto inferior direito)
    if x == n - 1 and y == n - 1 and labirinto[x][y] == 1:
        solucao[x][y] = 1
        return True

    # verifica se a posição é válida
    if posicao_valida(labirinto, x, y):

        # marca como parte do caminho
        solucao[x][y] = 1

        # AVANÇA: tenta mover para direita
        if resolver_recursivo(labirinto, x, y + 1, solucao):
            return True

        # AVANÇA: tenta mover para baixo
        if resolver_recursivo(labirinto, x + 1, y, solucao):
            return True

        # BACKTRACKING
        # remove do caminho (não levou à solução)
        solucao[x][y] = 0
        return False

    return False


# verifica se pode andar naquela posição
def posicao_valida(labirinto, x, y):
    n = len(labirinto)

    if 0 <= x < n and 0 <= y < n and labirinto[x][y] == 1:
        return True

    return False


# imprime o caminho encontrado
def imprimir(solucao):
    for linha in solucao:
        print(linha)


# EXEMPLO DE ENTRADA
labirinto = [
    [1, 0, 0, 0],
    [1, 1, 0, 1],
    [0, 1, 0, 0],
    [1, 1, 1, 1]
]

resolver_labirinto(labirinto)
