# Exercício 7 - análise da mochila (o texto está em analise_complexidade.md)
import ex06_mochila as mochila


def contar(alvo, pesos):
    mochila.contagem.clear()
    mochila.knapsack(alvo, pesos)
    total = sum(mochila.contagem.values())
    diferentes = len(mochila.contagem)
    return total, diferentes


def pior_caso(n):
    # pesos pares e alvo maior que a soma de todos, assim nada é cortado
    pesos = [2 * i for i in range(1, n + 1)]
    return sum(pesos) + 1, pesos


if __name__ == "__main__":
    print("=== Exercício 7 - Análise de complexidade ===")

    print("\n--- chamadas repetidas em knapsack(10, [1, 2, 3, 4, 5]) ---")
    total, diferentes = contar(10, [1, 2, 3, 4, 5])
    print(f"total: {total}   diferentes: {diferentes}   repetidas: {total - diferentes}")
    for (alvo, index), vezes in sorted(mochila.contagem.items()):
        if vezes > 1 and alvo > 0:
            print(f"   knapsack({alvo}, index={index}) foi chamada {vezes} vezes")
    print("Ex.: (7, index=3) aparece 2 vezes: pegando o 3, ou pegando o 1 e o 2.")

    print("\n--- crescimento (pesos 2, 4, ..., 2n) ---")
    print(f"{'n':>3} {'alvo':>5} {'chamadas':>9} {'diferentes':>11} {'repetidas':>10} {'%':>6}")
    for n in [4, 8, 12, 16, 20]:
        alvo, pesos = pior_caso(n)
        total, diferentes = contar(alvo, pesos)
        repetidas = total - diferentes
        print(f"{n:>3} {alvo:>5} {total:>9} {diferentes:>11} {repetidas:>10} "
              f"{100 * repetidas / total:>5.1f}%")

    print("\n--- conclusão ---")
    print("A cada 4 itens a mais as chamadas ficam umas 16 vezes maiores: O(2^n).")
    print("Quase tudo é repetido, então vale a pena guardar os resultados (exercício 8).")
