# Exercício 12 — QuickSort × QuickSelect: conclusões técnicas

Dados completos em `resultados/ex12_comparacao.csv`, gerados por
`python3 exercicios/ex12_comparacao.py`. Os dois algoritmos recebem cópias da mesma
lista, usam a mesma partição de Lomuto (último elemento como pivô) e o mesmo contador.
Uma troca vale três cópias.

## Dados aleatórios, buscando a mediana (média de 20 listas)

| n | comparações Sort | comparações Select | razão | cópias Sort | cópias Select | razão |
|---:|---:|---:|---:|---:|---:|---:|
| 1000 | 11163 | 3425 | 3,3x | 18651 | 4753 | 3,9x |
| 2000 | 24340 | 6637 | 3,7x | 40503 | 9771 | 4,1x |
| 4000 | 55002 | 12965 | 4,2x | 90339 | 19080 | 4,7x |
| 8000 | 121253 | 27817 | 4,4x | 198585 | 40538 | 4,9x |

- O QuickSelect gasta de **3,2 a 3,5 comparações por elemento**, praticamente constante:
  crescimento linear, **O(n)**.
- O QuickSort sobe de **11,2 para 15,2 comparações por elemento** quando n vai de 1000
  a 8000: é o fator `log n` de **O(n log n)**.
- Por isso a razão entre os dois cresce com n (de 3,3x para 4,4x).

<!-- pagina -->

## Cenários desfavoráveis (n = 2000)

| Entrada | índice k | comparações Sort | comparações Select | O que acontece |
|---|---:|---:|---:|---|
| ordenada | 0 | 1999000 | 1999000 | pivô é sempre o maior: o Select desce 1 por vez |
| ordenada | 1000 | 1999000 | 1499500 | metade dos níveis é evitada, ainda O(n²) |
| ordenada | 1999 | 1999000 | 1999 | o 1º pivô já é o alvo: para na 1ª partição |
| invertida | 0 | 1999000 | 1999 | o 1º pivô (menor) já é o alvo |
| invertida | 1000 | 1999000 | 1999000 | pior caso completo |
| invertida | 1999 | 1999000 | 3997 | resolve em duas partições |
| repetidos | 1000 | 206826 | 26712 | Lomuto degrada, mas o Select sofre bem menos |

O custo do QuickSelect depende de **onde** está o índice em relação aos pivôs. Em
entrada ordenada ou invertida ele pode ser excelente ou tão ruim quanto o QuickSort.

## Várias consultas sobre os mesmos dados

Simulei seleções independentes (cada uma numa cópia nova):

| n | comparações para ordenar uma vez | seleções que já custam mais |
|---:|---:|---:|
| 1000 | 11515 | 6 |
| 8000 | 122643 | 8 |

Depois de ordenar, cada consulta é só um acesso por índice, **O(1)**.

<!-- pagina -->

## Quando usar cada um

| Situação | Escolha | Motivo |
|---|---|---|
| Só a mediana, um percentil ou o k-ésimo valor | **QuickSelect** | O(n) médio; várias vezes menos comparações e cópias |
| Corte "top k" sem precisar da ordem entre eles | **QuickSelect** | a partição já separa os k menores dos demais |
| Muitas consultas por posição nos mesmos dados | **QuickSort** uma vez | a partir de umas 6 a 8 consultas compensa |
| Saída precisa estar ordenada (relatório, ranking, busca binária) | **QuickSort** | o Select não ordena os lados |
| Entrada possivelmente ordenada ou com muitos iguais | nenhum dos dois como está | trocar o pivô (aleatório ou mediana de três) e usar partição em três faixas |
| Precisa de garantia de pior caso | outro algoritmo | heapsort ou introsort; seleção por mediana das medianas (O(n)) |

## Conclusões

1. Alinhar o algoritmo ao objetivo evita trabalho inútil: ordenar tudo para achar um
   valor custa de 3 a 5 vezes mais nos testes aleatórios.
2. A diferença vem apenas da recursão: o QuickSort processa **os dois lados**
   (`T(n) = 2T(n/2) + n`), o QuickSelect **um só** (`T(n) = T(n/2) + n`).
3. Os dois compartilham o mesmo ponto fraco, a escolha fixa do último elemento como
   pivô, que leva a **O(n²)** e a uma recursão com profundidade O(n).
4. Limites da medição: foram contadas comparações entre elementos e cópias de trocas,
   não tempo de relógio; os resultados aleatórios usam sementes fixas (reprodutíveis).
