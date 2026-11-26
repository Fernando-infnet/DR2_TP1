# Exercício 12 - comparando QuickSort e QuickSelect
# (as conclusões escritas estão em conclusoes_quicksort_quickselect.md)
import csv
import os
import random
import sys

import ex10_quicksort_instrumentado as qs
from ex09_quicksort import gerar_lista
from ex11_quickselect import quickselect


def comparar(lista, k):
    # ordena uma cópia e anota os contadores
    qs.zerar()
    ordenada = qs.quicksort(lista[:])
    comp_sort, copias_sort = qs.comparacoes, qs.trocas * 3

    # roda o QuickSelect em outra cópia da mesma lista
    qs.zerar()
    valor = quickselect(lista[:], k)
    comp_select, copias_select = qs.comparacoes, qs.trocas * 3

    assert valor == ordenada[k]    # os dois têm que achar o mesmo número
    return comp_sort, comp_select, copias_sort, copias_select


def media_aleatorio(n, vezes=20):
    somas = [0, 0, 0, 0]
    for semente in range(vezes):
        resultado = comparar(gerar_lista("aleatorio", n, semente), n // 2)
        for i in range(4):
            somas[i] += resultado[i]
    return [round(s / vezes) for s in somas]


def quantas_selecoes(n):
    # quantos QuickSelect já gastam mais comparações que ordenar uma vez
    lista = gerar_lista("aleatorio", n)
    qs.zerar()
    qs.quicksort(lista[:])
    custo_ordenar = qs.comparacoes

    random.seed(42)
    qs.zerar()
    vezes = 0
    while qs.comparacoes <= custo_ordenar:
        quickselect(lista[:], random.randrange(n))
        vezes += 1
    return custo_ordenar, vezes


def mostrar(tipo, n, k, r):
    print(f"{tipo:<10} {n:>5} {k:>5} {r[0]:>10} {r[1]:>11} {r[2]:>12} {r[3]:>13}")


if __name__ == "__main__":
    sys.setrecursionlimit(10000)
    print("=== Exercício 12 - QuickSort x QuickSelect ===")
    titulo = (f"{'tipo':<10} {'n':>5} {'k':>5} {'comp. sort':>10} {'comp. select':>11} "
              f"{'cópias sort':>12} {'cópias select':>13}")
    linhas = []

    print("\n--- aleatório, buscando a mediana (média de 20 listas) ---")
    print(titulo)
    for n in [1000, 2000, 4000, 8000]:
        r = media_aleatorio(n)
        linhas.append(["aleatorio", n, n // 2, *r])
        mostrar("aleatorio", n, n // 2, r)

    print("\n--- outros cenários com n = 2000 (menor, mediana e maior) ---")
    print(titulo)
    for tipo in ["ordenado", "invertido", "repetidos"]:
        for k in [0, 1000, 1999]:
            r = comparar(gerar_lista(tipo, 2000), k)
            linhas.append([tipo, 2000, k, *r])
            mostrar(tipo, 2000, k, r)

    print("\n--- e se eu precisar de várias buscas? ---")
    for n in [1000, 8000]:
        custo, vezes = quantas_selecoes(n)
        print(f"n = {n}: ordenar custa {custo} comparações; com {vezes} QuickSelects já passa disso")

    arquivo = os.path.join(os.path.dirname(__file__), "..", "resultados", "ex12_comparacao.csv")
    with open(arquivo, "w", newline="") as f:
        escritor = csv.writer(f)
        escritor.writerow(["tipo", "n", "k", "comp_sort", "comp_select", "copias_sort", "copias_select"])
        escritor.writerows(linhas)
    print("\nsalvo em resultados/ex12_comparacao.csv")

    print("\n--- conclusão ---")
    print("Para achar um valor só (mediana, k-ésimo) o QuickSelect é melhor: O(n) contra O(n log n).")
    print("Para várias buscas compensa ordenar uma vez e depois acessar direto, O(1).")
    print("Com lista ordenada e pivô no final os dois podem cair em O(n²).")
