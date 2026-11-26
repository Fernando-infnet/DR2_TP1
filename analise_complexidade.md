# Exercício 7 — Análise de complexidade da mochila recursiva

Função analisada: `knapsack(target, weights, index)` do exercício 6
(`exercicios/ex06_mochila.py`). Os números desta análise saem de
`python3 exercicios/ex07_complexidade.py`.

## Por que escolhi a mochila

Ela faz **duas chamadas por item** (usa ou não usa o peso) e, dependendo dos pesos,
resolve **o mesmo subproblema várias vezes**. É onde a redundância aparece com mais
clareza e onde a programação dinâmica (exercício 8) tem mais efeito.

```python
if target == 0:                              # caso base: a soma deu o alvo
    return [[]]
if target < 0 or index == len(weights):      # caso base: passou ou acabaram os pesos
    return []
peso = weights[index]
combinacoes = []
for c in knapsack(target - peso, weights, index + 1):    # usando o peso
    combinacoes.append([peso] + c)
combinacoes += knapsack(target, weights, index + 1)      # sem usar
return combinacoes
```

<!-- pagina -->

## Chamadas redundantes

O resultado de uma chamada depende só de `(target, index)`, porque `weights` não
muda. Duas chamadas com o mesmo par fazem exatamente o mesmo trabalho.

Exemplo com `knapsack(7, [1, 2, 3, 4])`, mostrando o começo da árvore como `(alvo, índice)`:

```text
(7,0)
├─ usa 1 ─ (6,1)
│          ├─ usa 2 ─ (4,2)
│          │          ├─ usa 3 ─ (1,3)
│          │          └─ não ─── (4,3)   <== subproblema (4,3)
│          └─ não ─── (6,2)
└─ não ─── (7,1)
           ├─ usa 2 ─ (5,2)
           └─ não ─── (7,2)
                      ├─ usa 3 ─ (4,3)   <== o mesmo (4,3), recalculado
                      └─ não ─── (7,3)
```

Escolher `{1, 2}` ou `{3}` deixa o mesmo alvo (4) no mesmo índice (3). A recursão pura
não se lembra disso e refaz toda a subárvore.

Medição em `knapsack(10, [1, 2, 3, 4, 5])`: **61 chamadas**, só **40 subproblemas
distintos**, ou seja, **21 redundantes**. Alguns exemplos:

| Chamada repetida | Vezes | Escolhas que chegam à mesma soma |
|---|---:|---|
| `(7, 3)` | 2 | `{3}` ou `{1,2}` |
| `(5, 5)` | 3 | `{5}`, `{1,4}` ou `{2,3}` |
| `(3, 5)` | 3 | `{2,5}`, `{3,4}` ou `{1,2,4}` |

<!-- pagina -->

## Crescimento do número de chamadas

Pior caso: pesos `2, 4, …, 2n` e alvo maior que a soma de todos, para que nenhum ramo
seja podado.

| n | alvo | chamadas | distintas | redundantes | % repetido | vezes o anterior |
|---:|---:|---:|---:|---:|---:|---:|
| 4 | 21 | 31 | 25 | 6 | 19,4% | - |
| 8 | 73 | 511 | 129 | 382 | 74,8% | 16,5x |
| 12 | 157 | 8191 | 377 | 7814 | 95,4% | 16,0x |
| 16 | 273 | 131071 | 833 | 130238 | 99,4% | 16,0x |
| 20 | 421 | 2097151 | 1561 | 2095590 | 99,9% | 16,0x |

As chamadas são exatamente `2^(n+1) − 1`. Somar 4 itens multiplica o trabalho por
`2^4 = 16`. Já os subproblemas distintos crescem devagar (polinomialmente).

<!-- pagina -->

## Classificação em Big O

Cada chamada faz no máximo duas chamadas, cada uma com um item a menos:

```text
T(n) = 2·T(n−1) + O(1)
     = 1 + 2 + 4 + … + 2^n
     = 2^(n+1) − 1        =>  O(2^n)
```

| Medida | Mochila pura | Observação |
|---|---|---|
| Chamadas (pior caso) | **O(2^n)** | exponencial em `n` |
| Pilha de recursão | **O(n)** | um nível por item |
| Montagem das respostas | proporcional ao número de soluções `S` (até O(n²·S)) | cada `[peso] + c` copia uma lista |
| Subproblemas distintos | O(n·alvo) | limite que a memoização alcança |

O **melhor caso** é O(1) (alvo 0). Com alvo pequeno, a poda `target < 0` reduz muito a
árvore, mas não muda o pior caso.

<!-- pagina -->

## Problemas encontrados

1. **Explosão combinatória:** n = 20 já faz mais de 2 milhões de chamadas.
2. **Trabalho repetido:** no maior teste, 99,9% das chamadas são redundantes.
3. **Memória das soluções:** listar todas as combinações custa caro mesmo sem repetição.
4. **Quando não há o que reaproveitar:** com pesos `1, 2, 4, 8, …` nenhuma soma se repete,
   então todas as chamadas são distintas (a memoização não ajuda nesse caso).

## Solução

Guardar o resultado de cada `(target, index)` (memoização). Cada subproblema passa a
ser calculado uma vez: no máximo `2·n·alvo + 1` chamadas, **O(n·alvo)**. Para n = 20, as
chamadas caem de 2.097.151 para 2.701 (776x menos) — ver `exercicios/ex08_memoizacao.py`.

<!-- pagina -->

## As outras recursões deste trabalho

| Função (exercício) | Chamadas / tempo | Pilha | Há chamadas repetidas? |
|---|---|---|---|
| `mult` (1) | O(y) | O(y) | Não: cadeia linear |
| `factor` (2) | O(√x) divisões no pior caso | O(log x) | Não |
| `power` (3) | O(log y) | O(log y) | Não, porque `metade` é guardada |
| `percorrer` (4) | O(N) entradas, mais ordenação | O(altura) | Não: cada pasta uma vez |
| `teams` (5) | até O(2^n); saída O(k·C(n,k)) | O(n) | Sim: o mesmo sufixo e `k` reaparecem |
| `knapsack` (6) | O(2^n) | O(n) | Sim (analisado acima) |
| `quicksort` (9) | O(n log n) médio, O(n²) pior | O(log n) médio, O(n) pior | Não: partições disjuntas |
| `quickselect` (11) | O(n) médio, O(n²) pior | O(log n) médio, O(n) pior | Não: segue um lado só |
