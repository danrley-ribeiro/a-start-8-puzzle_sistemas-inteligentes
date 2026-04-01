"""
Módulo heuristicas.py - Funções heurísticas para o 8-puzzle.

Contém as 4 variações de heurística exigidas pelo trabalho, todas
implementadas matematicamente (sem regras codificadas manualmente).
Cada função recebe uma instância de Estado e retorna um valor inteiro
representando a estimativa de custo até o estado objetivo.

O estado objetivo considerado é: (1, 2, 3, 4, 5, 6, 7, 8, 0),
onde cada valor v (v != 0) deve estar na posição (v - 1).

Variações implementadas:

1. custo_uniforme(estado):
   Retorna sempre 0, transformando o A* em busca de custo uniforme
   (apenas o custo real g(n) é considerado na prioridade).

2. heuristica_nao_admissivel(estado):
   Calcula a distância de Manhattan e multiplica por 2. Como superestima
   o custo real, não é admissível, podendo levar a soluções sub-ótimas.

3. heuristica_admissivel_simples(estado):
   Conta a quantidade de peças fora da posição correta (excluindo o
   espaço vazio). É admissível pois nunca superestima: cada peça fora
   do lugar precisa de pelo menos 1 movimento para ser corrigida.

4. heuristica_admissivel_precisa(estado):
   Calcula a soma das distâncias de Manhattan de cada peça até sua
   posição objetivo. É admissível e mais informada que a anterior,
   pois fornece uma estimativa mais próxima do custo real.

Cálculo da posição objetivo de uma peça de valor v:
    linha_objetivo = (v - 1) // 3
    coluna_objetivo = (v - 1) % 3

Cálculo da posição atual de uma peça no índice i:
    linha_atual = i // 3
    coluna_atual = i % 3

Distância de Manhattan de uma peça:
    |linha_atual - linha_objetivo| + |coluna_atual - coluna_objetivo|
"""

from estado import Estado


def custo_uniforme(estado):
    return 0


def heuristica_nao_admissivel(estado):
    distancia_total = 0
    for indice in range(9):
        valor = estado.tabuleiro[indice]
        if valor != 0:
            linha_atual = indice // 3
            coluna_atual = indice % 3
            linha_objetivo = (valor - 1) // 3
            coluna_objetivo = (valor - 1) % 3
            distancia_total += abs(linha_atual - linha_objetivo) + abs(coluna_atual - coluna_objetivo)
    return distancia_total * 2


def heuristica_admissivel_simples(estado):
    quantidade_fora_do_lugar = 0
    for indice in range(9):
        valor = estado.tabuleiro[indice]
        if valor != 0 and valor != Estado.OBJETIVO[indice]:
            quantidade_fora_do_lugar += 1
    return quantidade_fora_do_lugar


def heuristica_admissivel_precisa(estado):
    distancia_total = 0
    for indice in range(9):
        valor = estado.tabuleiro[indice]
        if valor != 0:
            linha_atual = indice // 3
            coluna_atual = indice % 3
            linha_objetivo = (valor - 1) // 3
            coluna_objetivo = (valor - 1) % 3
            distancia_total += abs(linha_atual - linha_objetivo) + abs(coluna_atual - coluna_objetivo)
    return distancia_total
