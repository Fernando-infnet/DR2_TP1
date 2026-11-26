# Exercício 10 - o mesmo QuickSort do exercício 9, agora com contadores
import csv
import os
import sys

from ex09_quicksort import gerar_lista

comparacoes = 0
trocas = 0


def zerar():
    global comparacoes, trocas
    comparacoes = 0
    trocas = 0


def trocar(lista, i, j):
    global trocas
    trocas += 1    # cada troca vale 3 cópias: aux = a, a = b, b = aux
    lista[i], lista[j] = lista[j], lista[i]


def particionar(lista, inicio, fim):
    global comparacoes
    pivo = lista[fim]
    i = inicio
    for j in range(inicio, fim):
        comparacoes += 1
        if lista[j] <= pivo:
            trocar(lista, i, j)
            i += 1
    trocar(lista, i, fim)
    return i


def quicksort(lista, inicio=0, fim=None):
    if fim is None:
        fim = len(lista) - 1
    if inicio >= fim:    # caso base
        return lista
    p = particionar(lista, inicio, fim)
    quicksort(lista, inicio, p - 1)
    quicksort(lista, p + 1, fim)
    return lista


if __name__ == "__main__":
    sys.setrecursionlimit(10000)
    print("=== Exercício 10 - QuickSort instrumentado ===")

    print("\n--- conferindo com uma lista pequena: [1, 2, 3, 4] ---")
    zerar()
    quicksort([1, 2, 3, 4])
    print(f"comparações = {comparacoes} (na mão: 3 + 2 + 1 = 6)")
    print(f"trocas = {trocas} (na mão: 4 + 3 + 2 = 9)   cópias = {trocas * 3}")

    print("\n--- resultados ---")
    print(f"{'tipo':<10} {'n':>5} {'comparações':>12} {'trocas':>9} {'cópias':>9}")
    resultados = {}
    for tipo in ["ordenado", "invertido", "aleatorio", "repetidos"]:
        for n in [500, 1000, 2000]:
            zerar()
            quicksort(gerar_lista(tipo, n))
            resultados[(tipo, n)] = (comparacoes, trocas, trocas * 3)
            print(f"{tipo:<10} {n:>5} {comparacoes:>12} {trocas:>9} {trocas * 3:>9}")
        print()

    print("--- comparando os cenários: de n = 1000 para n = 2000 ---")
    for tipo in ["ordenado", "invertido", "aleatorio", "repetidos"]:
        vezes = resultados[(tipo, 2000)][0] / resultados[(tipo, 1000)][0]
        print(f"{tipo:<10} as comparações ficaram {vezes:.2f} vezes maiores")
    pior = resultados[("ordenado", 2000)][0] / resultados[("aleatorio", 2000)][0]
    print(f"com n = 2000 o ordenado fez {pior:.0f} vezes mais comparações que o aleatório")

    arquivo = os.path.join(os.path.dirname(__file__), "..", "resultados", "ex10_quicksort.csv")
    os.makedirs(os.path.dirname(arquivo), exist_ok=True)
    with open(arquivo, "w", newline="") as f:
        escritor = csv.writer(f)
        escritor.writerow(["tipo", "n", "comparacoes", "trocas", "copias"])
        for (tipo, n), valores in resultados.items():
            escritor.writerow([tipo, n, *valores])
    print("\nsalvo em resultados/ex10_quicksort.csv")

    print("\n--- conclusão ---")
    print("Ordenado e invertido fazem n(n-1)/2 comparações, que quadruplicam quando n dobra: O(n²).")
    print("No aleatório pouco mais que dobra: O(n log n). Muitos repetidos também pioram.")
    print("Na lista ordenada ele ainda troca cada elemento com ele mesmo, cópia à toa.")
