## Resolução de Labirinto com Backtracking

Este projeto implementa um algoritmo de **Backtracking** para resolver o problema de um labirinto representado por uma matriz.

O objetivo é encontrar um caminho do ponto inicial `(0,0)` até o destino `(n-1, n-1)`, onde:

* `1` representa caminhos livres
* `0` representa paredes

O algoritmo explora possíveis caminhos de forma recursiva, testando movimentos válidos e retrocedendo (**backtracking**) sempre que encontra um bloqueio ou caminho sem saída.

### Como funciona

* Marca posições válidas como parte do caminho
* Tenta avançar (direita e baixo)
* Se não houver solução, desfaz a escolha e tenta outro caminho

### Estruturas utilizadas

* Matriz para representar o labirinto
* Matriz auxiliar para armazenar a solução
* Recursão para controle do fluxo e retrocesso

### Resultado

Ao final, o algoritmo imprime uma matriz com o caminho encontrado da entrada até a saída do labirinto.
