Trabalho Prático 1 - Métodos de Busca (8-Puzzle com A*)

Disciplina: Sistemas Inteligentes - UFSC
Professora: Nathalia da Cruz Alves


1. Métodos/funções principais e suas relações com o algoritmo A*

O projeto está dividido em 6 módulos:

- estado.py (classe Estado): representa o tabuleiro como uma tupla de 9 elementos.
  - e_objetivo(): teste de parada do A* — verifica se o estado atual é o objetivo.
  - gerar_sucessores(): função de expansão — gera todos os estados vizinhos movendo o espaço vazio.

- no.py (classe No): nó da árvore de busca com atributos custo_g, custo_h e custo_f.
  - custo_f = custo_g + custo_h implementa diretamente f(n) = g(n) + h(n) do A*.
  - __lt__: compara nós por custo_f para a fila de prioridade.
  - reconstruir_caminho(): percorre os pais até a raiz para montar a solução.

- heuristicas.py: contém as 4 funções h(n) (detalhadas na seção 3).

- busca.py (função busca_a_estrela): implementação genérica do A* que recebe estado inicial e função heurística.

- utils.py: verificação de solubilidade (contagem de inversões) e exportação dos resultados em .txt.

- main.py: ponto de entrada — lê tabuleiro, escolhe algoritmo, executa e exibe métricas.


2. Gerenciamento da fronteira

A fronteira é uma fila de prioridade (min-heap) via heapq. Três verificações são feitas:

Verificação 1 - Lazy deletion ao extrair:

    no_atual = heapq.heappop(fronteira)
    if no_atual.estado.tabuleiro in visitados:
        continue

Se o estado já foi visitado, o nó extraído é descartado.

Verificação 2 - Sucessor já visitado:

    for estado_sucessor, movimento in no_atual.estado.gerar_sucessores():
        if estado_sucessor.tabuleiro in visitados:
            continue

Estados já expandidos são ignorados na geração de sucessores.

Verificação 3 - Sucessor já na fronteira com custo menor ou igual:

    novo_custo_g = no_atual.custo_g + 1
    custo_anterior = custos_na_fronteira.get(estado_sucessor.tabuleiro, None)
    if custo_anterior is not None and novo_custo_g >= custo_anterior:
        continue
    custos_na_fronteira[estado_sucessor.tabuleiro] = novo_custo_g

Um dicionário mapeia cada estado ao menor custo_g na fronteira. Se o novo caminho não é melhor, o sucessor é ignorado. Se é melhor, o registro é atualizado e o nó antigo permanece no heap mas será descartado pela verificação 1.


3. Descrição das heurísticas

3.1 Custo Uniforme (h(n) = 0): retorna sempre 0, fazendo f(n) = g(n). Garante ótimo mas explora muitos nós.

3.2 Não admissível (Manhattan x 2): calcula a distância de Manhattan e multiplica por 2, superestimando. Visita poucos nós mas pode perder a otimalidade.

3.3 Admissível simples (peças fora do lugar): conta quantas peças não estão na posição correta. Admissível (nunca superestima) mas pouco informada — faixa de 0 a 8.

3.4 Admissível precisa (Manhattan): soma das distâncias de Manhattan de cada peça. Admissível e mais informada — faixa de 0 a ~30+.

Todas usam cálculo matemático da posição objetivo: linha = (valor - 1) // 3, coluna = (valor - 1) % 3.

Valores das heurísticas para os casos de teste:

Caso                          | h=0 | Não adm. | Peças fora | Manhattan | Custo real
Fácil (1 2 3 4 5 6 Ø 7 8)    |  0  |    4     |     2      |     2     |     2
Médio 1 (1 3 5 4 Ø 6 7 2 8)  |  0  |   12     |     4      |     6     |     8
Médio 2 (4 1 3 7 2 5 Ø 8 6)  |  0  |   12     |     6      |     6     |     6
Difícil 1 (8 6 7 2 5 4 3 Ø 1)|  0  |   42     |     7      |    21     |    31
Difícil 2 (6 4 7 8 5 Ø 3 2 1)|  0  |   42     |     7      |    21     |    31

Manhattan é a mais precisa entre as admissíveis (valores mais próximos do custo real). A não admissível ultrapassa o custo real em todos os casos (ex: 42 vs 31). Peças fora do lugar tem faixa muito estreita (máx 8), dificultando a diferenciação entre estados.


4. Análise de desempenho - Tabela comparativa

Caso     | Algoritmo             | Caminho | Nós visitados | Maior fronteira | Tempo (s)
---------|-----------------------|---------|---------------|-----------------|----------
Fácil    | 1-Custo Uniforme      |    2    |       6       |        6        |  0.0001
         | 2-Não Admissível      |    2    |       3       |        3        |  0.0000
         | 3-Admissível Simples  |    2    |       3       |        3        |  0.0000
         | 4-Admissível Precisa  |    2    |       3       |        3        |  0.0000
Médio 1  | 1-Custo Uniforme      |    8    |     272       |      181        |  0.0012
         | 2-Não Admissível      |    8    |       9       |       10        |  0.0001
         | 3-Admissível Simples  |    8    |      25       |       21        |  0.0001
         | 4-Admissível Precisa  |    8    |      16       |       14        |  0.0001
Médio 2  | 1-Custo Uniforme      |    6    |      72       |       54        |  0.0002
         | 2-Não Admissível      |    6    |       7       |        7        |  0.0001
         | 3-Admissível Simples  |    6    |       7       |        7        |  0.0000
         | 4-Admissível Precisa  |    6    |       7       |        7        |  0.0000
Difícil 1| 1-Custo Uniforme      |   31    |  181.439      |   25.180        |  1.0205
         | 2-Não Admissível      |   31    |     336       |      224        |  0.0074
         | 3-Admissível Simples  |   31    |  124.876      |   24.880        |  0.8654
         | 4-Admissível Precisa  |   31    |    7.327      |    3.791        |  0.0750
Difícil 2| 1-Custo Uniforme      |   31    |  181.440      |   25.158        |  1.0048
         | 2-Não Admissível      |   31    |     470       |      303        |  0.0087
         | 3-Admissível Simples  |   31    |  122.290      |   24.866        |  0.8703
         | 4-Admissível Precisa  |   31    |   12.247      |    6.327        |  0.1144

Custo Uniforme explora praticamente todo o espaço de estados nos casos difíceis. Admissível Simples melhora pouco pois sua estimativa é fraca. Manhattan reduz os nós visitados em ~17x comparado à simples. Não Admissível é a mais rápida em nós, mas sem garantia de ótimo.


5. Objetivos alcançados e limitações

Todos os objetivos foram alcançados: as 4 variações implementadas, métricas exibidas (nós visitados, tamanho do caminho, tempo, maior fronteira), arquivo .txt com fronteira e visitados gerado, heurísticas calculadas matematicamente e fronteira gerenciada com heapq.

Limitações:
- A implementação é adequada para o 8-puzzle (181.440 estados), mas não escalaria para o 15-puzzle sem otimizações como IDA* ou pattern databases.
- Lazy deletion pode inflar temporariamente o tamanho da fronteira, pois nós obsoletos ficam no heap até serem extraídos.
- A heurística não admissível (Manhattan x 2) coincidiu com o ótimo nos testes, mas isso não é garantido para todos os casos.
