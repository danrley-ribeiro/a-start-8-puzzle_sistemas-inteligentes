8-Puzzle com Algoritmo A*

Trabalho Prático 1 - Métodos de Busca
Disciplina: Sistemas Inteligentes - UFSC
Professora: Nathalia da Cruz Alves


1. Sobre

Resolve o jogo 8-puzzle utilizando 4 variações do algoritmo A*:

  1. Custo Uniforme (sem heurística — h(n) = 0)
  2. A* com heurística não admissível (Manhattan x 2)
  3. A* com heurística admissível simples (peças fora do lugar)
  4. A* com heurística admissível precisa (distância de Manhattan)


2. Como executar

Requisitos: Python 3.x (sem dependências externas).

Via linha de comando:

    python main.py -t 123456078 -a 4

Parâmetros:
  -t  Tabuleiro inicial: 9 dígitos (0 a 8) sem espaços, onde 0 é o espaço vazio.
  -a  Algoritmo: 1, 2, 3 ou 4 (conforme lista acima).

Modo interativo (sem parâmetros):

    python main.py

O programa solicita o tabuleiro e o algoritmo via terminal.


3. Entrada

O tabuleiro é representado por 9 dígitos de 0 a 8 em sequência, onde 0 é o espaço vazio.

Exemplo: 123456078 corresponde ao tabuleiro:

    1 2 3
    4 5 6
    Ø 7 8


4. Saída

O programa exibe:
  - Sequência de movimentos do espaço vazio para resolver o puzzle.
  - Métricas de desempenho:
    a) Total de nós visitados
    b) Tamanho do caminho (número de movimentos)
    c) Tempo de execução em segundos
    d) Maior tamanho da fronteira
  - Dois arquivos .txt gerados automaticamente:
    - resultado_busca.txt: fronteira e visitados no momento do término.
    - caminho_solucao.txt: caminho da solução encontrada.


5. Estrutura do projeto

  - main.py: ponto de entrada (leitura de parâmetros e execução)
  - estado.py: representação do tabuleiro (classe Estado)
  - no.py: nó da árvore de busca (classe No)
  - heuristicas.py: 4 funções heurísticas
  - busca.py: implementação genérica do A*
  - utils.py: verificação de solubilidade e exportação de resultados
