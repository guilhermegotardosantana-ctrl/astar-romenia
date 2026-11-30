# -*- coding: utf-8 -*-
# desafio4.py — Desafio da Fase 4: range(1, 7) em vez de [1, 2, 3]
from mapa import mapa_romenia, heuristica_bucareste


def expandir(no, explorados):
    f_atual, g_atual, cidade_atual, caminho = no
    filhos = []
    for vizinho, custo_estrada in mapa_romenia[cidade_atual]:
        if vizinho in explorados:
            continue
        novo_g = g_atual + custo_estrada
        novo_f = novo_g + heuristica_bucareste[vizinho]
        filhos.append((novo_f, novo_g, vizinho, caminho + [vizinho]))
    return filhos


inicio = 'Arad'
fronteira = [(heuristica_bucareste[inicio], 0, inicio, [inicio])]
explorados = set()

for rodada in range(1, 7):
    fronteira.sort(key=lambda no: no[0])
    no = fronteira.pop(0)
    cidade = no[2]
    explorados.add(cidade)
    print(f'Rodada {rodada}: saiu {cidade} (f={no[0]}, g={no[1]})')
    if cidade == 'Bucharest':
        print('   >> Bucharest saiu com f = 418, ou seja, já é a resposta,')
        print('      mas o programa não sabe parar e vai expandir mesmo assim.')
    fronteira = fronteira + expandir(no, explorados)

print()
print('O que falta: o TESTE DE OBJETIVO, ou seja,')
print("   if cidade == 'Bucharest': devolver o caminho e parar.")
print('É isso que a Fase 5 acrescenta junto com o while.')
