"""
Módulo main.py - Ponto de entrada do programa 8-puzzle com algoritmo A*.

Trabalho Prático 1 - Métodos de Busca
Disciplina: Sistemas Inteligentes - UFSC
Professora: Nathalia da Cruz Alves
Alunos: Danrley Ribeiro e

Este programa resolve o jogo 8-puzzle utilizando 4 variações do algoritmo A*:
  1. Custo Uniforme (sem heurística - h(n) = 0)
  2. A* com heurística não admissível (Manhattan x 2)
  3. A* com heurística admissível simples (peças fora do lugar)
  4. A* com heurística admissível precisa (distância de Manhattan)

Uso via linha de comando:
  python main.py -t 123456078 -a 4

Parâmetros:
  -t  Tabuleiro inicial: 9 dígitos (0 a 8) sem espaços, onde 0 é o vazio.
  -a  Algoritmo de busca: 1, 2, 3 ou 4.

Se nenhum parâmetro for passado, o programa entra em modo interativo.

Saída:
  - Sequência de movimentos do espaço vazio para resolver o puzzle.
  - Métricas de desempenho:
    a) Total de nós visitados
    b) Tamanho do caminho (número de movimentos)
    c) Tempo de execução em segundos
    d) Maior tamanho da fronteira (lista de abertos)
  - Arquivo TXT contendo a fronteira e os visitados no momento do término
    da execução (item e).

Estrutura modular do projeto:
  - estado.py: classe Estado (representação do tabuleiro)
  - no.py: classe No (nó da árvore de busca)
  - heuristicas.py: funções heurísticas (4 variações)
  - busca.py: algoritmo A* genérico
  - utils.py: funções auxiliares (solubilidade, exportação, formatação)
"""

import sys
import time

from estado import Estado
from busca import busca_a_estrela
from heuristicas import (
    custo_uniforme,
    heuristica_nao_admissivel,
    heuristica_admissivel_simples,
    heuristica_admissivel_precisa,
)
from utils import verificar_solubilidade, exportar_resultado_para_arquivo, exportar_caminho_para_arquivo


OPCOES_DE_ALGORITMO = {
    "1": ("Custo Uniforme (sem heurística)", custo_uniforme),
    "2": ("A* com heurística não admissível", heuristica_nao_admissivel),
    "3": ("A* com heurística admissível simples (peças fora do lugar)", heuristica_admissivel_simples),
    "4": ("A* com heurística admissível precisa (distância de Manhattan)", heuristica_admissivel_precisa),
}


def validar_tabuleiro(entrada):
    if len(entrada) != 9:
        print("Erro: o tabuleiro deve conter exatamente 9 dígitos (0 a 8).")
        return None

    digitos_validos = set("012345678")
    if set(entrada) - digitos_validos:
        print("Erro: apenas os dígitos de 0 a 8 são permitidos.")
        return None

    numeros = [int(caractere) for caractere in entrada]
    if sorted(numeros) != list(range(9)):
        print("Erro: cada dígito de 0 a 8 deve aparecer exatamente uma vez.")
        return None

    return numeros


def validar_algoritmo(entrada):
    if entrada not in OPCOES_DE_ALGORITMO:
        print("Erro: o algoritmo deve ser 1, 2, 3 ou 4.")
        return None
    return entrada


def ler_tabuleiro_interativo():
    print("Digite o tabuleiro inicial (9 dígitos de 0 a 8, sem espaços).")
    print("Use 0 para representar o espaço vazio.")
    print("Exemplo: 123456078")
    print("Digite 9 para sair.")
    print()

    while True:
        entrada = input("> ").strip()
        if entrada == "9":
            return None
        numeros = validar_tabuleiro(entrada)
        if numeros is not None:
            return numeros
        print("Tente novamente.")


def escolher_algoritmo_interativo():
    print()
    print("Escolha o algoritmo de busca:")
    for chave, (nome, _) in OPCOES_DE_ALGORITMO.items():
        print(f"  {chave}. {nome}")
    print("  9. Sair")
    print()

    while True:
        escolha = input("Opção (1-4 ou 9 para sair): ").strip()
        if escolha == "9":
            return None
        if validar_algoritmo(escolha) is not None:
            return escolha
        print("Opção inválida. Digite 1, 2, 3, 4 ou 9.")


def exibir_resultado(resultado, nome_algoritmo, tempo_de_execucao):
    print()
    print("=" * 50)
    print(f"Algoritmo: {nome_algoritmo}")
    print("=" * 50)

    sequencia_caminho = resultado["sequencia_caminho"]

    print()
    print("Sequência de movimentos do espaço vazio:")
    for numero_passo, (movimento, _) in enumerate(sequencia_caminho):
        if movimento is not None:
            print(f"  {numero_passo}. {movimento}")

    print()
    print("--- Métricas ---")
    print(f"a) Total de nós visitados: {resultado['total_nos_visitados']}")
    print(f"b) Tamanho do caminho: {resultado['tamanho_caminho']}")
    print(f"c) Tempo de execução: {tempo_de_execucao:.4f} segundos")
    print(f"d) Maior tamanho da fronteira: {resultado['maior_tamanho_fronteira']}")


def executar_busca(tabuleiro_inicial, opcao_algoritmo):
    if not verificar_solubilidade(tabuleiro_inicial):
        print("Este tabuleiro não possui solução (número ímpar de inversões).")
        return

    estado_inicial = Estado(tabuleiro_inicial)

    if estado_inicial.e_objetivo():
        print("O tabuleiro já está no estado objetivo!")
        return

    nome_algoritmo, funcao_heuristica = OPCOES_DE_ALGORITMO[opcao_algoritmo]

    print()
    print("Tabuleiro inicial:")
    print(estado_inicial)
    print()
    print(f"Executando: {nome_algoritmo}...")

    momento_inicio = time.time()
    resultado = busca_a_estrela(estado_inicial, funcao_heuristica)
    momento_fim = time.time()

    tempo_de_execucao = momento_fim - momento_inicio

    if resultado is None:
        print("Nenhuma solução encontrada.")
        return

    exibir_resultado(resultado, nome_algoritmo, tempo_de_execucao)

    nome_arquivo_resultado = exportar_resultado_para_arquivo(resultado)
    nome_arquivo_caminho = exportar_caminho_para_arquivo(resultado)
    print()
    print(f"e) Fronteira e visitados exportados para: {nome_arquivo_resultado}")
    print(f"   Caminho da solução exportado para: {nome_arquivo_caminho}")


def interpretar_argumentos():
    argumentos = sys.argv[1:]

    tabuleiro_entrada = None
    algoritmo_entrada = None

    indice = 0
    while indice < len(argumentos):
        if argumentos[indice] == "-t" and indice + 1 < len(argumentos):
            tabuleiro_entrada = argumentos[indice + 1]
            indice += 2
        elif argumentos[indice] == "-a" and indice + 1 < len(argumentos):
            algoritmo_entrada = argumentos[indice + 1]
            indice += 2
        else:
            print(f"Argumento desconhecido: {argumentos[indice]}")
            print("Uso: python main.py -t 123456078 -a 4")
            return None, None
            indice += 1

    return tabuleiro_entrada, algoritmo_entrada


def main():
    print("=" * 50)
    print("  8-PUZZLE - Métodos de Busca (A*)")
    print("=" * 50)
    print()

    tabuleiro_entrada, algoritmo_entrada = interpretar_argumentos()

    if tabuleiro_entrada is not None and algoritmo_entrada is not None:
        tabuleiro_inicial = validar_tabuleiro(tabuleiro_entrada)
        if tabuleiro_inicial is None:
            return
        opcao_algoritmo = validar_algoritmo(algoritmo_entrada)
        if opcao_algoritmo is None:
            return
        executar_busca(tabuleiro_inicial, opcao_algoritmo)
    else:
        tabuleiro_inicial = ler_tabuleiro_interativo()
        if tabuleiro_inicial is None:
            return
        opcao_algoritmo = escolher_algoritmo_interativo()
        if opcao_algoritmo is None:
            print("Saindo...")
            return
        executar_busca(tabuleiro_inicial, opcao_algoritmo)


if __name__ == "__main__":
    main()
