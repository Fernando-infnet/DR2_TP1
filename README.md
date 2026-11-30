# DR1 TP3 — Recursão, Programação Dinâmica, QuickSort e QuickSelect

## Vídeo explicativo

**[Assistir no Google Drive](https://drive.google.com/file/d/1PkIz23MGCp6faffbgtawpiK_i4GwZ_wc/view?usp=sharing)**

[![Print do vídeo explicativo](video_print.png)](https://drive.google.com/file/d/1PkIz23MGCp6faffbgtawpiK_i4GwZ_wc/view?usp=sharing)

No vídeo explico os exercícios 3, 6, 8 e 9.

## Sobre o trabalho

Disciplina: Velocidade e Qualidade com Estruturas de Dados e Algoritmos.

Fiz tudo em Python 3, um arquivo para cada exercício. Cada um pode ser rodado sozinho e
mostra os testes e a conclusão no final.

## Organização

| Arquivo / pasta | O que é |
|---|---|
| `exercicios/` | Os 12 exercícios (`ex01_…py` até `ex12_…py`). |
| `analise_complexidade.md` | Análise do exercício 7. |
| `conclusoes_quicksort_quickselect.md` | Conclusões do exercício 12. |
| `resultados/` | Tabelas em CSV dos exercícios 10 e 12. |
| `dados/arvore_exemplo/` | Pastas usadas no exercício 4. |
| `evidencias/` e `screenshots/` | Saída de cada exercício e os prints. |

## Como rodar

```bash
python3 exercicios/ex01_multiplicacao.py        # qualquer exercício
python3 exercicios/ex04_diretorios.py CAMINHO   # o 4 aceita uma pasta
```

## Escolhas que fiz

- Na multiplicação escrevi `y - 1` como `y + (-1)`, para usar só somas. Se `y` for
  negativo, troco o sinal dos dois números.
- Na fatoração, `factor(0)` devolve `[0]` e negativos começam com `-1`, assim multiplicar
  os fatores sempre volta no número original.
- Na potência divido o expoente por 2, para ficar O(log y).
- No exercício 4 uso `os.listdir`, que lê só uma pasta; quem desce é a recursão.
- Na mochila cada peso é usado no máximo uma vez e considero pesos positivos.
- No exercício 10 copiei o QuickSort do 9 e coloquei os contadores. O QuickSelect usa
  essa mesma partição, assim a comparação do exercício 12 é justa.

## Complexidade

| Função | Tempo | Pilha |
|---|---|---|
| `mult` | O(y) | O(y) |
| `factor` | O(√x) no pior caso | O(log x) |
| `power` | O(log y) | O(log y) |
| `percorrer` | O(N) itens, mais a ordenação | O(profundidade) |
| `teams` | até O(2^n) | O(n) |
| `knapsack` | O(2^n) | O(n) |
| `knapsack_memo` | O(n·alvo) chamadas | O(n), mais o memo |
| `quicksort` | O(n log n) médio, O(n²) pior | O(log n) médio, O(n) pior |
| `quickselect` | O(n) médio, O(n²) pior | O(log n) médio, O(n) pior |

## Limitações

- O Python limita a recursão em 1000 chamadas. Nos exercícios com listas ordenadas grandes
  eu aumento o limite com `sys.setrecursionlimit`.
- `O(n·alvo)` depende do valor do alvo (pseudopolinomial).
- Os tempos mudam a cada execução; as contagens não.

Os prints são imagens geradas a partir das saídas salvas em `evidencias/`.
