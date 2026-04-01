"""
Módulo busca.py - Implementação do algoritmo A* genérico para o 8-puzzle.

Contém a função principal busca_a_estrela(), que executa o algoritmo A*
(ou custo uniforme, dependendo da heurística fornecida) para encontrar
o menor caminho do estado inicial até o estado objetivo.

Estruturas de dados utilizadas:
- Fronteira (lista de abertos): implementada como uma fila de prioridade
  (min-heap) usando o módulo heapq da biblioteca padrão. A prioridade de
  cada nó é dada pelo custo_f = custo_g + custo_h.
- Visitados (lista de fechados): implementado como um conjunto (set) de
  tuplas de tabuleiro para verificação O(1) de pertinência.
- Registro de custos na fronteira: dicionário que mapeia cada tabuleiro
  ao menor custo_g conhecido na fronteira, permitindo verificar se um
  estado já está na fronteira com custo superior.

Gerenciamento da fronteira - verificações antes de adicionar um estado:
1. Se o estado já foi visitado (está no conjunto de fechados), ele é
   ignorado e não é adicionado à fronteira.
2. Se o estado já está na fronteira com um custo_g menor ou igual ao
   novo, ele é ignorado (o caminho existente já é pelo menos tão bom).
3. Se o estado já está na fronteira mas com custo_g maior, o novo nó
   é adicionado (com custo menor) e o registro é atualizado. O nó antigo
   permanece no heap mas será descartado quando extraído (lazy deletion),
   pois ao ser extraído seu estado já terá sido visitado.

Retorno da função:
- resultado: dicionário contendo o caminho encontrado, total de nós
  visitados, tamanho do caminho, maior tamanho da fronteira, e os
  estados da fronteira e visitados no momento do término (para
  exportação em arquivo).
- None: caso não exista solução.
"""

import heapq
from no import No


def busca_a_estrela(estado_inicial, funcao_heuristica):
    custo_heuristica_inicial = funcao_heuristica(estado_inicial)
    no_inicial = No(estado_inicial, custo_h=custo_heuristica_inicial)

    fronteira = []
    heapq.heappush(fronteira, no_inicial)

    custos_na_fronteira = {estado_inicial.tabuleiro: 0}

    visitados = set()

    total_nos_visitados = 0
    maior_tamanho_fronteira = 1

    while fronteira:
        no_atual = heapq.heappop(fronteira)

        if no_atual.estado.tabuleiro in visitados:
            continue

        visitados.add(no_atual.estado.tabuleiro)
        total_nos_visitados += 1

        if no_atual.estado.e_objetivo():
            sequencia_caminho = no_atual.reconstruir_caminho()

            estados_na_fronteira = []
            for no_restante in fronteira:
                estados_na_fronteira.append(list(no_restante.estado.tabuleiro))

            estados_visitados = []
            for tabuleiro_visitado in visitados:
                estados_visitados.append(list(tabuleiro_visitado))

            quantidade_movimentos = len(sequencia_caminho) - 1

            resultado = {
                "sequencia_caminho": sequencia_caminho,
                "total_nos_visitados": total_nos_visitados,
                "tamanho_caminho": quantidade_movimentos,
                "maior_tamanho_fronteira": maior_tamanho_fronteira,
                "fronteira_final": estados_na_fronteira,
                "visitados_final": estados_visitados,
            }
            return resultado

        for estado_sucessor, movimento in no_atual.estado.gerar_sucessores():
            if estado_sucessor.tabuleiro in visitados:
                continue

            novo_custo_g = no_atual.custo_g + 1
            custo_anterior = custos_na_fronteira.get(estado_sucessor.tabuleiro, None)

            if custo_anterior is not None and novo_custo_g >= custo_anterior:
                continue

            custos_na_fronteira[estado_sucessor.tabuleiro] = novo_custo_g
            custo_heuristica = funcao_heuristica(estado_sucessor)
            novo_no = No(
                estado_sucessor,
                no_pai=no_atual,
                movimento=movimento,
                custo_g=novo_custo_g,
                custo_h=custo_heuristica,
            )
            heapq.heappush(fronteira, novo_no)

        tamanho_atual_fronteira = len(fronteira)
        if tamanho_atual_fronteira > maior_tamanho_fronteira:
            maior_tamanho_fronteira = tamanho_atual_fronteira

    return None
