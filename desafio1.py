# -*- coding: utf-8 -*-
# desafio1.py — Desafios da Fase 1
from mapa import mapa_romenia, heuristica_bucareste

print('Desafio 1 - cidades com exatamente 1 estrada:')
for cidade in mapa_romenia:
    if len(mapa_romenia[cidade]) == 1:
        print('  ', cidade)

print()
print('Desafio 2 - cidades com h(n) menor que 200 km:')
for cidade in heuristica_bucareste:
    if heuristica_bucareste[cidade] < 200:
        print(f'   {cidade:<15} h = {heuristica_bucareste[cidade]} km')

print()
print('Desafio 3 - estrada mais longa do mapa:')
maior_custo = 0
maior_par = None
for cidade in mapa_romenia:
    for vizinho, custo in mapa_romenia[cidade]:
        if custo > maior_custo:
            maior_custo = custo
            maior_par = (cidade, vizinho)
print(f'   {maior_par[0]} - {maior_par[1]}: {maior_custo} km')
