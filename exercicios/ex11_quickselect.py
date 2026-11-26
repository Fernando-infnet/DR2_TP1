# Exercício 11 - QuickSelect
import sys
from statistics import median

import ex10_quicksort_instrumentado as qs
from ex09_quicksort import gerar_lista
from ex10_quicksort_instrumentado import particionar    # mesma partição do QuickSort


def quickselect(lista, k, inicio=0, fim=None, mostrar=False):
    if fim is None:
        if k < 0 or k >= len(lista):
            raise IndexError("índice fora da lista")
        fim = len(lista) - 1

    # caso base: sobrou só um elemento
    if inicio == fim:
        return lista[inicio]

    p = particionar(lista, inicio, fim)
    if mostrar:
        print(f"pivô {lista[p]} foi para o índice {p} (quero o {k}): {lista}")

    # caso base: o pivô caiu no índice que eu quero, pode parar
    if p == k:
        return lista[p]
    if k < p:
        return quickselect(lista, k, inicio, p - 1, mostrar)    # só a esquerda
    return quickselect(lista, k, p + 1, fim, mostrar)           # só a direita


def mediana(lista):
    n = len(lista)
    meio = quickselect(lista[:], n // 2)    # [:] faz uma cópia
    if n % 2 == 1:
        return meio
    # quantidade par: média dos dois do meio
    antes = quickselect(lista[:], n // 2 - 1)
    return (antes + meio) / 2


if __name__ == "__main__":
    sys.setrecursionlimit(10000)
    print("=== Exercício 11 - QuickSelect ===")
    dados = [29, 10, 14, 37, 13, 5, 41, 22, 8]

    print(f"\n--- mediana de {dados} (índice 4) ---")
    print("mediana:", quickselect(dados[:], 4, mostrar=True))

    print("\n--- qualquer índice ---")
    for k in range(len(dados)):
        print(f"k = {k}: {quickselect(dados[:], k):>2}   (sorted: {sorted(dados)[k]})")
    try:
        quickselect(dados[:], 9)
    except IndexError as erro:
        print("k = 9:", erro)

    print("\n--- testando a mediana ---")
    testes = {
        "ímpar": dados,
        "par": [7, 1, 9, 3, 8, 2],
        "repetidos": [4, 4, 1, 4, 2, 2],
        "aleatório 5000": gerar_lista("aleatorio", 5000),
    }
    for nome, lista in testes.items():
        print(f"{nome}: {mediana(lista)}   (statistics.median: {median(lista)})")

    print("\n--- comparações para achar a mediana de 5001 números ---")
    lista = gerar_lista("aleatorio", 5001)
    qs.zerar()
    quickselect(lista[:], 2500)
    print("QuickSelect:", qs.comparacoes)
    qs.zerar()
    qs.quicksort(lista[:])
    print("QuickSort:  ", qs.comparacoes)

    print("\n--- conclusão ---")
    print("O QuickSelect só continua no lado que tem o índice, por isso é O(n) em média.")
    print("No pior caso (pivô sempre ruim) é O(n²), igual ao QuickSort.")
