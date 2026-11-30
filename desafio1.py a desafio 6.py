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


