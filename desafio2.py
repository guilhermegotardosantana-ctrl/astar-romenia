# -*- coding: utf-8 -*-
# desafio2.py — Desafios da Fase 2
from mapa import mapa_romenia, heuristica_bucareste


def custo_da_estrada(origem, destino):
    for vizinho, custo in mapa_romenia[origem]:
        if vizinho == destino:
            return custo
    return None


def custo_do_caminho(caminho):
    total = 0
    for i in range(len(caminho) - 1):
        total = total + custo_da_estrada(caminho[i], caminho[i + 1])
    return total


def mostrar_g_h_f(caminho):
    print(f'  {"cidade":<15} {"g(n)":>5} {"h(n)":>5} {"f(n)":>5}')
    for i in range(len(caminho)):
        cidade = caminho[i]
        g = custo_do_caminho(caminho[:i + 1])
        h = heuristica_bucareste[cidade]
        print(f'  {cidade:<15} {g:>5} {h:>5} {g + h:>5}')


longo = ['Arad', 'Timisoara', 'Lugoj', 'Mehadia', 'Drobeta',
         'Craiova', 'Pitesti', 'Bucharest']

print('Desafio 1 - custo do caminho pelo sul:')
print('  ', ' -> '.join(longo))
print('   custo =', custo_do_caminho(longo), 'km')

print()
print('Desafio 2 - valores g, h, f ao longo desse caminho:')
mostrar_g_h_f(longo)

print()
for i in range(len(longo)):
    cidade = longo[i]
    f = custo_do_caminho(longo[:i + 1]) + heuristica_bucareste[cidade]
    if f > 418:
        print(f'   O f passa de 418 já em {cidade} (f = {f}).')
        break
