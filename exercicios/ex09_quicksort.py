# Exercício 9 - QuickSort usando o último elemento como pivô
import random
import sys
import time


def particionar(lista, inicio, fim):
    pivo = lista[fim]    # último elemento
    i = inicio           # onde vai o próximo número menor ou igual ao pivô
    for j in range(inicio, fim):
        if lista[j] <= pivo:
            lista[i], lista[j] = lista[j], lista[i]
            i += 1
    lista[i], lista[fim] = lista[fim], lista[i]    # pivô vai para o lugar dele
    return i


def quicksort(lista, inicio=0, fim=None, mostrar=False):
    if fim is None:
        fim = len(lista) - 1

    # caso base: 0 ou 1 elemento já está ordenado
    if inicio >= fim:
        return lista

    p = particionar(lista, inicio, fim)
    if mostrar:
        print(f"pivô {lista[p]}: esquerda {lista[inicio:p]}  direita {lista[p + 1:fim + 1]}")
    quicksort(lista, inicio, p - 1, mostrar)
    quicksort(lista, p + 1, fim, mostrar)
    return lista


def gerar_lista(tipo, n, semente=42):
    random.seed(semente)    # mesma semente gera a mesma lista
    if tipo == "ordenado":
        return list(range(n))
    if tipo == "invertido":
        return list(range(n - 1, -1, -1))
    if tipo == "repetidos":
        return [random.randrange(10) for _ in range(n)]
    lista = list(range(n))    # aleatório
    random.shuffle(lista)
    return lista


if __name__ == "__main__":
    print("=== Exercício 9 - QuickSort ===")

    print("\n--- partições de [7, 2, 9, 4, 1, 8, 3, 6] ---")
    print("ordenado:", quicksort([7, 2, 9, 4, 1, 8, 3, 6], mostrar=True))

    print("\n--- ordenado, invertido e aleatório ---")
    for tipo in ["ordenado", "invertido", "aleatorio", "repetidos"]:
        lista = gerar_lista(tipo, 10)
        print(f"{tipo:<10} antes:  {lista}")
        print(f"{'':<10} depois: {quicksort(lista[:])}")

    print("\n--- problema com lista grande já ordenada ---")
    try:
        quicksort(gerar_lista("ordenado", 2000))
    except RecursionError:
        print("quicksort de 2000 números ordenados deu RecursionError")
    sys.setrecursionlimit(10000)    # aumento o limite para conseguir medir

    print("\n--- tempo ---")
    for tipo in ["ordenado", "invertido", "aleatorio"]:
        for n in [1000, 2000, 4000]:
            lista = gerar_lista(tipo, n)
            inicio = time.perf_counter()
            quicksort(lista)
            tempo = (time.perf_counter() - inicio) * 1000
            print(f"{tipo:<10} n = {n}: {tempo:.1f} ms")

    print("\n--- conclusão ---")
    print("Com a lista ordenada ou invertida o pivô é sempre o maior ou o menor, um lado fica")
    print("vazio e a recursão vai até a profundidade n: O(n²), uns 4x mais lento quando n dobra.")
    print("Com dados aleatórios as partições ficam mais equilibradas: O(n log n).")
