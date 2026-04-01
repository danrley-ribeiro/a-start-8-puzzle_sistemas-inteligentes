"""
Módulo no.py - Nó da árvore de busca para o 8-puzzle.

Define a classe No, que representa um nó na árvore de busca do algoritmo A*.
Cada nó armazena:
- estado: a configuração atual do tabuleiro (instância de Estado).
- no_pai: referência ao nó pai na árvore de busca (None para a raiz).
- movimento: a direção do movimento do espaço vazio que gerou este estado
  a partir do pai (ex: "cima", "baixo", "esquerda", "direita").
- custo_g: custo acumulado do caminho desde o estado inicial até este nó.
- custo_h: valor estimado pela heurística do custo restante até o objetivo.
- custo_f: custo total estimado (custo_g + custo_h), usado como prioridade
  na fila de busca.

Funcionalidades:
- __lt__: comparação entre nós pelo custo_f, necessária para o heapq
  (fila de prioridade) funcionar corretamente.
- reconstruir_caminho(): percorre os nós pai recursivamente até a raiz
  e retorna a lista ordenada de tuplas (movimento, tabuleiro) que formam
  a solução, incluindo o estado inicial sem movimento.
"""


class No:

    def __init__(self, estado, no_pai=None, movimento=None, custo_g=0, custo_h=0):
        self.estado = estado
        self.no_pai = no_pai
        self.movimento = movimento
        self.custo_g = custo_g
        self.custo_h = custo_h
        self.custo_f = custo_g + custo_h

    def __lt__(self, outro):
        return self.custo_f < outro.custo_f

    def reconstruir_caminho(self):
        sequencia = []
        no_atual = self
        while no_atual is not None:
            sequencia.append((no_atual.movimento, no_atual.estado.tabuleiro))
            no_atual = no_atual.no_pai
        sequencia.reverse()
        return sequencia
