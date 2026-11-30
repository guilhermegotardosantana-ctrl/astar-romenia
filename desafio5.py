# -*- coding: utf-8 -*-
# desafio5.py — Desafios da Fase 5
from mapa import mapa_romenia, heuristica_bucareste


def busca(inicio, objetivo, chave, testar_ao_gerar=False):
    """Busca genérica. 'chave' diz por qual posição do nó ordenar."""
    fronteira = [(heuristica_bucareste[inicio], 0, inicio, [inicio])]
    explorados = set()

    while fronteira:
        fronteira.sort(key=chave)
        f_atual, g_atual, cidade_atual, caminho = fronteira.pop(0)

        if not testar_ao_gerar and cidade_atual == objetivo:
            return caminho, g_atual

        if cidade_atual in explorados:
            continue
        explorados.add(cidade_atual)

        for vizinho, custo_estrada in mapa_romenia[cidade_atual]:
            if vizinho not in explorados:
                novo_g = g_atual + custo_estrada
                novo_f = novo_g + heuristica_bucareste[vizinho]
                if testar_ao_gerar and vizinho == objetivo:
                    return caminho + [vizinho], novo_g
                fronteira.append((novo_f, novo_g, vizinho, caminho + [vizinho]))

    return None, float('inf')


def mostrar(titulo, resultado):
    caminho, custo = resultado
    print(titulo)
    print('   ', ' -> '.join(caminho))
    print('   custo =', custo, 'km')
    print()


mostrar('A* normal (ordena por f, testa ao retirar):',
        busca('Arad', 'Bucharest', lambda no: no[0]))

# Desafio 1: ordenar só por h = busca gulosa
mostrar('Desafio 1 - gulosa (ordena só por h):',
        busca('Arad', 'Bucharest', lambda no: heuristica_bucareste[no[2]]))

# Desafio 2: teste de objetivo ao GERAR o filho
mostrar('Desafio 2 - teste de objetivo ao gerar o filho:',
        busca('Arad', 'Bucharest', lambda no: no[0], testar_ao_gerar=True))

print('Por que deu 450 no desafio 2: ao expandir Fagaras (f=415) o filho')
print('Bucharest nasce com g=450 e a busca para na hora. O Bucharest de 418,')
print('que só nasce ao expandir Pitesti (f=417), nunca chega a existir.')
