# -*- coding: utf-8 -*-
# desafio3.py — Desafios da Fase 3
from mapa import mapa_romenia, heuristica_bucareste


def gerar_filhos(no):
    """Gera os filhos de um nó (sem conjunto de explorados, como na Fase 3)."""
    f_atual, g_atual, cidade_atual, caminho = no
    filhos = []
    for vizinho, custo_estrada in mapa_romenia[cidade_atual]:
        novo_g = g_atual + custo_estrada
        novo_f = novo_g + heuristica_bucareste[vizinho]
        filhos.append((novo_f, novo_g, vizinho, caminho + [vizinho]))
    return filhos


def resumo(fronteira):
    return ', '.join(f'{c}({f})' for f, g, c, cam in fronteira)


# ----- Desafio 1: expandir Sibiu à mão -----
fronteira = [(366, 0, 'Arad', ['Arad'])]
no = fronteira.pop(0)
fronteira = fronteira + gerar_filhos(no)
fronteira.sort(key=lambda no: no[0])
no = fronteira.pop(0)                      # sai Sibiu (f = 393)
fronteira = fronteira + gerar_filhos(no)   # expande Sibiu
fronteira.sort(key=lambda no: no[0])

print('Desafio 1 - fronteira depois de expandir Sibiu (ordenada por f):')
print('  ', resumo(fronteira))
print('   Arad apareceu porque Sibiu tem estrada de volta para Arad e ainda')
print('   não existe o conjunto de explorados (isso é a Fase 4).')

# ----- Desafio 2: ordenar por g em vez de f -----
fronteira = [(366, 0, 'Arad', ['Arad'])]
no = fronteira.pop(0)
fronteira = fronteira + gerar_filhos(no)
fronteira.sort(key=lambda no: no[1])       # posição 1 = g
primeiro = fronteira.pop(0)

print()
print('Desafio 2 - ordenando por g (posição 1):')
print(f'   Sai primeiro: {primeiro[2]} (g = {primeiro[1]}).')
print('   Esse critério é a busca de custo uniforme (só olha o que já andou).')
