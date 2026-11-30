# astar-romenia

Busca A* de Arad a Bucareste (Russell & Norvig, cap. 3),
feita em 6 fases na disciplina Engenharia de Software.

Aluno: Guilherme Gotardo Santana

## Como rodar

    python a_estrela.py

## Resultado

Arad -> Sibiu -> Rimnicu Vilcea -> Pitesti -> Bucharest
(418 km em 4 passos, igual à Figura 3.24 do livro)

## Fases

| Arquivo | Conteúdo |
|---|---|
| mapa.py | dados: mapa e heurística |
| fase1_explorar.py | navegar nos dados |
| fase2_caminhos.py | custo de caminho e g, h, f |
| fase3_fronteira.py | nó de busca e fronteira |
| fase4_expandir.py | função expandir e conjunto de explorados |
| fase5_busca.py | busca A* com while |
| a_estrela.py | programa completo |
| desafio1.py a desafio6.py | desafios de cada fase |

## Prints que eu alterei (a partir da Fase 3)

Mudei só o texto dos prints. A lógica do código continua a mesma.
Escrevi cada print do meu jeito para mostrar que entendi o que ele mostra.

### fase3_fronteira.py

| Antes | Depois | Por quê |
|---|---|---|
| `Fronteira no começo:` | `Fronteira inicial (só tem Arad):` | deixa claro que só Arad está na lista |
| `Nó retirado:` | `Retirei da fronteira o nó:` | o pop(0) tira o nó da lista |
| `f = ... \| g = ... \| cidade = ... \| caminho = ...` | `resumo -> f: ... \| g: ... \| cidade: ... \| caminho: ...` | é o nó aberto em 4 partes |
| `Fronteira agora:` | `Fronteira depois do pop(0) (tem que estar vazia):` | depois de tirar Arad não sobra nada |
| `Fronteira depois de expandir Arad (ordem de inserção):` | `Filhos de Arad na fronteira, do jeito que entraram (sem ordenar):` | os filhos entram na ordem do mapa |
| `Fronteira ordenada pelo f (posição 0 da tupla):` | `A mesma fronteira, ordenada do menor f para o maior:` | o sort põe o menor f na frente |
| `Próximo nó a expandir: Sibiu com f = 393` | `Próxima cidade a expandir: Sibiu (é a de menor f, f = 393 )` | Sibiu é a escolhida porque tem o menor f |

### fase4_expandir.py

| Antes | Depois | Por quê |
|---|---|---|
| `fronteira: Cidade(f=...), ...` | `Fronteira -> Cidade [f=...] \| ...` | mostra cada cidade com seu f |
| `Rodada N: expandindo X (f=..., g=...)` | `>> Rodada N: saiu da fronteira X \| g=... e f=...` | a cidade sai da fronteira antes de ser expandida |
| `explorados:` | `Já explorados:` | são as cidades que não podem voltar |

### fase5_busca.py

| Antes | Depois | Por quê |
|---|---|---|
| `Caminho:` | `Melhor rota encontrada:` | o A* devolve a rota de menor custo |
| `Custo :` | `Distância total        :` | o custo aqui são os km |
| `Passos :` | `Quantidade de estradas :` | passos = estradas = cidades - 1 |

### a_estrela.py

| Antes | Depois | Por quê |
|---|---|---|
| `--- Busca A* de X para Y ---` | `=== Iniciando o A*: de X até Y ===` | avisa que a busca começou |
| `N. Expandindo: X \| g(n)=.., h(n)=.. -> f(n)=..` | `Passo N: tirei X da fronteira \| g=.. + h=.. = f=..` | mostra que f = g + h |
| `fronteira:` | `Fronteira agora:` | é a fronteira depois de cada passo |
| `--- Resultado ---` | `=== Resultado final ===` | separa o rastro do resultado |
| `Caminho encontrado:` | `Rota:` | mais curto |
| `Custo real total: X km em N passos` | `Distância total: X km (N estradas)` | passos são estradas |
| `Não foi possível encontrar um caminho.` | `Nenhuma rota existe entre essas cidades.` | é o caso em que o A* devolve None |
| `ATENÇÃO: o livro espera 418 km...` | `ERRO: o livro espera 418 km em 4 passos. Revise o código.` | só aparece se o algoritmo quebrar |
| `--- Outras origens (sem rastro) ---` | `=== Testando outras cidades de partida (sem rastro) ===` | são testes com outras origens |
| `Timisoara  536 km  ...` | `Saindo de Timisoara  -> 536 km \| ...` | fica claro de onde a rota sai |

Não mudei a linha `Conferido: igual ao livro (418 km, 4 passos).`, porque o checklist da entrega pede exatamente esse texto.

## Desafios

| Arquivo | Resposta curta |
|---|---|
| desafio1.py (Fase 1) | 1 estrada: Giurgiu, Eforie e Neamt. Estrada mais longa: Fagaras-Bucharest (211 km) |
| desafio2.py (Fase 2) | caminho pelo sul = 733 km; o f passa de 418 já em Timisoara (447) |
| desafio3.py (Fase 3) | Arad aparece (646) porque ainda não há o conjunto de explorados; ordenando por g sai Zerind primeiro (custo uniforme) |
| desafio4.py (Fase 4) | Bucharest sai com f = 418 mas o programa não para; falta o teste de objetivo |
| desafio5.py (Fase 5) | gulosa e teste ao gerar dão 450 km; o certo é 418 km |
| desafio6.py (Fase 6) | com h = 0 o resultado é 418 km, mas em 14 voltas em vez de 6; Lugoj 504 km, Mehadia 434 km, Eforie 269 km |
