# -*- coding: utf-8 -*-
# fase3_fronteira.py — Fase 3: o nó de busca e a fronteira, feitos à mão.
# Rode com: python fase3_fronteira.py

# ----- PASSO 1: importar os dados -----
from mapa import mapa_romenia, heuristica_bucareste

# ----- PASSO 2: montar o nó inicial e a fronteira -----
# Um nó é uma tupla com 4 posições: (f, g, cidade, caminho)
inicio = 'Arad'
g = 0
h = heuristica_bucareste[inicio]
no_inicial = (g + h, g, inicio, [inicio])

fronteira = [no_inicial]
print('Fronteira inicial (só tem Arad):', fronteira)

# ----- PASSO 3: tirar o primeiro nó da fronteira -----
no = fronteira.pop(0)
f_atual, g_atual, cidade_atual, caminho = no
print()
print('Retirei da fronteira o nó:', no)
print(' resumo -> f:', f_atual, '| g:', g_atual, '| cidade:', cidade_atual,
      '| caminho:', caminho)
print('Fronteira depois do pop(0) (tem que estar vazia):', fronteira)

# ----- PASSO 4: gerar os filhos (vizinhos) do nó retirado -----
for vizinho, custo_estrada in mapa_romenia[cidade_atual]:
    novo_g = g_atual + custo_estrada
    novo_h = heuristica_bucareste[vizinho]
    novo_f = novo_g + novo_h
    novo_caminho = caminho + [vizinho]
    fronteira.append((novo_f, novo_g, vizinho, novo_caminho))

print()
print('Filhos de Arad na fronteira, do jeito que entraram (sem ordenar):')
for item in fronteira:
    print('  >', item)

# ----- PASSO 5: ordenar a fronteira pelo f -----
fronteira.sort(key=lambda no: no[0])
print()
print('A mesma fronteira, ordenada do menor f para o maior:')
for item in fronteira:
    print('  >', item)

# ----- PASSO 6: o próximo nó a ser expandido -----
proximo = fronteira.pop(0)
print()
print('Próxima cidade a expandir:', proximo[2], '(é a de menor f, f =', proximo[0], ')')
