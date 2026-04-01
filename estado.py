"""
Módulo estado.py - Representação do tabuleiro 8-puzzle.

Define a classe Estado que encapsula uma configuração do tabuleiro 3x3.
O tabuleiro é representado internamente como uma tupla de 9 elementos,
onde o valor 0 indica a posição vazia (espaço em branco). O mapeamento
linear para a grade 3x3 é:

    índice 0 | índice 1 | índice 2
    índice 3 | índice 4 | índice 5
    índice 6 | índice 7 | índice 8

O estado objetivo único considerado neste trabalho é:
    1 | 2 | 3
    4 | 5 | 6
    7 | 8 |   (vazio)

Funcionalidades:
- e_objetivo(): verifica se o estado atual é o estado objetivo.
- gerar_sucessores(): gera todos os estados sucessores válidos a partir
  do estado atual, retornando pares (novo_estado, direção_do_movimento).
  As direções possíveis do espaço vazio são: cima, baixo, esquerda, direita.
- __eq__ e __hash__: baseados na tupla do tabuleiro, permitindo uso
  eficiente em conjuntos e dicionários.
- __repr__: representação textual legível do tabuleiro.
"""

class Estado:

    OBJETIVO = (1, 2, 3, 4, 5, 6, 7, 8, 0)

    MOVIMENTOS_POR_POSICAO = {
        0: [1, 3],
        1: [0, 2, 4],
        2: [1, 5],
        3: [0, 4, 6],
        4: [1, 3, 5, 7],
        5: [2, 4, 8],
        6: [3, 7],
        7: [4, 6, 8],
        8: [5, 7],
    }

    NOMES_DOS_MOVIMENTOS = {
        -3: "cima",
        3: "baixo",
        -1: "esquerda",
        1: "direita",
    }

    def __init__(self, tabuleiro):
        self.tabuleiro = tuple(tabuleiro)
        self.posicao_vazio = self.tabuleiro.index(0)

    def e_objetivo(self):
        return self.tabuleiro == self.OBJETIVO

    def gerar_sucessores(self):
        sucessores = []
        for posicao_destino in self.MOVIMENTOS_POR_POSICAO[self.posicao_vazio]:
            novo_tabuleiro = list(self.tabuleiro)
            novo_tabuleiro[self.posicao_vazio], novo_tabuleiro[posicao_destino] = (
                novo_tabuleiro[posicao_destino],
                novo_tabuleiro[self.posicao_vazio],
            )
            diferenca = posicao_destino - self.posicao_vazio
            nome_movimento = self.NOMES_DOS_MOVIMENTOS[diferenca]
            sucessores.append((Estado(novo_tabuleiro), nome_movimento))
        return sucessores

    def __eq__(self, outro):
        return isinstance(outro, Estado) and self.tabuleiro == outro.tabuleiro

    def __hash__(self):
        return hash(self.tabuleiro)

    def __repr__(self):
        linhas = []
        for inicio_linha in range(0, 9, 3):
            celulas = []
            for coluna in range(3):
                valor = self.tabuleiro[inicio_linha + coluna]
                celulas.append(" " if valor == 0 else str(valor))
            linhas.append(" | ".join(celulas))
        return "\n".join(linhas)
