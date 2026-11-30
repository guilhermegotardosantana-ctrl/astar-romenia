# -*- coding: utf-8 -*-
# desafio6.py — Desafios da Fase 6
from mapa import mapa_romenia, heuristica_bucareste


def busca_contando(inicio, objetivo, grafo, heuristica):
    """A* que também devolve quantas voltas o while deu (desafio 3)."""
    fronteira = [(heuristica[inicio], 0, inicio, [inicio])]
    explorados = set()
    iteracoes = 0

    while fronteira:
        iteracoes = iteracoes + 1
        fronteira.sort(key=lambda no: no[0])
        f_atual, g_atual, cidade_atual, caminho = fronteira.pop(0)

        if cidade_atual == objetivo:
            return caminho, g_atual, iteracoes

        if cidade_atual in explorados:
            continue
        explorados.add(cidade_atual)

        for vizinho, custo_estrada in grafo.get(cidade_atual, []):
            if vizinho not in explorados:
                novo_g = g_atual + custo_estrada
                novo_f = novo_g + heuristica[vizinho]
                fronteira.append((novo_f, novo_g, vizinho, caminho + [vizinho]))

    return None, float('inf'), iteracoes


# Desafio 1: heurística zero = busca de custo uniforme
h_zero = {c: 0 for c in mapa_romenia}
c1, k1, i1 = busca_contando('Arad', 'Bucharest', mapa_romenia, heuristica_bucareste)
c2, k2, i2 = busca_contando('Arad', 'Bucharest', mapa_romenia, h_zero)

print('Desafio 1 - heurística real x heurística zero:')
print(f'   h real: {k1} km em {i1} voltas do while')
print(f'   h = 0 : {k2} km em {i2} voltas do while')
print('   O custo é o mesmo, mas a heurística economiza trabalho.')

# Desafio 2: outras origens
print()
print('Desafio 2 - outras origens:')
for origem in ['Lugoj', 'Mehadia', 'Eforie']:
    c, k, i = busca_contando(origem, 'Bucharest', mapa_romenia, heuristica_bucareste)
    print(f'   {origem:<8} {k:>3} km | {" -> ".join(c)}')

# Desafio 3: número de voltas no resultado
print()
print('Desafio 3 - voltas do laço em cada busca:')
for origem in ['Arad', 'Timisoara', 'Oradea', 'Craiova', 'Iasi']:
    c, k, i = busca_contando(origem, 'Bucharest', mapa_romenia, heuristica_bucareste)
    print(f'   {origem:<10} {k:>3} km em {i} voltas')
