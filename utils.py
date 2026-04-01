"""
Módulo utils.py - Funções auxiliares para o 8-puzzle.

Contém utilitários usados pelo programa principal:

- verificar_solubilidade(tabuleiro):
  Verifica se um tabuleiro é solúvel, ou seja, se é possível alcançar o
  estado objetivo a partir dele. Para o 8-puzzle com o objetivo
  (1,2,3,4,5,6,7,8,0), um tabuleiro é solúvel se e somente se o número
  de inversões for par. Uma inversão ocorre quando uma peça com valor
  maior aparece antes de uma peça com valor menor na sequência linear
  do tabuleiro (ignorando o espaço vazio).

- exportar_resultado_para_arquivo(resultado, nome_arquivo):
  Salva a fronteira e os visitados no momento do término da execução
  em um arquivo TXT, conforme exigido pelo item (e) do trabalho.

- exportar_caminho_para_arquivo(resultado, nome_arquivo):
  Gera um arquivo TXT com cada passo da solução exibido como uma
  matriz 3x3, precedido pelo movimento realizado.

- formatar_tabuleiro_como_texto(tabuleiro):
  Converte uma tupla ou lista de 9 elementos em uma representação
  textual legível do tabuleiro 3x3 (formato matricial).
"""

def verificar_solubilidade(tabuleiro):
    quantidade_inversoes = 0
    for indice_atual in range(9):
        valor_atual = tabuleiro[indice_atual]
        if valor_atual == 0:
            continue
        for indice_posterior in range(indice_atual + 1, 9):
            valor_posterior = tabuleiro[indice_posterior]
            if valor_posterior == 0:
                continue
            if valor_atual > valor_posterior:
                quantidade_inversoes += 1
    return quantidade_inversoes % 2 == 0


def formatar_tabuleiro_como_texto(tabuleiro):
    linhas = []
    for inicio_linha in range(0, 9, 3):
        celulas = []
        for coluna in range(3):
            valor = tabuleiro[inicio_linha + coluna]
            celulas.append("Ø" if valor == 0 else str(valor))
        linhas.append(" ".join(celulas))
    return "\n".join(linhas)


def exportar_resultado_para_arquivo(resultado, nome_arquivo="resultado_busca.txt"):
    with open(nome_arquivo, "w", encoding="utf-8") as arquivo:
        arquivo.write("=== FRONTEIRA (estados abertos) ===\n\n")
        for indice, tabuleiro in enumerate(resultado["fronteira_final"]):
            arquivo.write(f"Estado {indice + 1}:\n")
            arquivo.write(formatar_tabuleiro_como_texto(tabuleiro) + "\n\n")

        arquivo.write("=== VISITADOS (estados fechados) ===\n\n")
        for indice, tabuleiro in enumerate(resultado["visitados_final"]):
            arquivo.write(f"Estado {indice + 1}:\n")
            arquivo.write(formatar_tabuleiro_como_texto(tabuleiro) + "\n\n")

    return nome_arquivo


def exportar_caminho_para_arquivo(resultado, nome_arquivo="caminho_solucao.txt"):
    sequencia_caminho = resultado["sequencia_caminho"]
    with open(nome_arquivo, "w", encoding="utf-8") as arquivo:
        for numero_passo, (movimento, tabuleiro) in enumerate(sequencia_caminho):
            if movimento is None:
                arquivo.write(f"Estado inicial:\n")
            else:
                arquivo.write(f"Passo {numero_passo} - {movimento}:\n")
            arquivo.write(formatar_tabuleiro_como_texto(tabuleiro) + "\n\n")
    return nome_arquivo
