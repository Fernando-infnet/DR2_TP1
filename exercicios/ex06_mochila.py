# Exercício 6 - problema da mochila (só recursão)

# quantas vezes cada (target, index) foi chamado; uso nos exercícios 7 e 8
contagem = {}


def knapsack(target, weights, index=0):
    contagem[(target, index)] = contagem.get((target, index), 0) + 1

    # caso base 1: a soma deu exatamente o alvo
    if target == 0:
        return [[]]
    # caso base 2: passou do alvo ou acabaram os pesos (considero pesos positivos)
    if target < 0 or index == len(weights):
        return []

    peso = weights[index]
    combinacoes = []
    # opção 1: colocando esse peso na mochila
    for c in knapsack(target - peso, weights, index + 1):
        combinacoes.append([peso] + c)
    # opção 2: sem colocar esse peso
    combinacoes += knapsack(target, weights, index + 1)
    return combinacoes


if __name__ == "__main__":
    print("=== Exercício 6 - Mochila recursiva ===")

    print("\n--- testes com pesos diferentes ---")
    testes = [
        (20, [11, 8, 7, 6, 5]),
        (10, [1, 2, 3, 4, 5, 6]),
        (15, [3, 5, 7, 9, 11, 13]),
        (10, [5, 5, 5]),        # três itens de peso 5
        (7, [2, 4, 6]),         # sem solução
        (0, [4, 9]),            # alvo zero: mochila vazia
        (50, [10, 20]),         # alvo maior que tudo
    ]
    for alvo, pesos in testes:
        print(f"knapsack({alvo}, {pesos})")
        print("   ", knapsack(alvo, pesos))

    print("\n--- quantas chamadas (alvo 1000, nenhum caminho é cortado) ---")
    for n in [4, 8, 12, 16]:
        contagem.clear()
        knapsack(1000, list(range(1, n + 1)))
        print(f"n = {n:>2}: {sum(contagem.values())} chamadas")

    print("\n--- conclusão ---")
    print("Cada peso gera duas chamadas, então são até 2^(n+1) - 1 chamadas: O(2^n).")
    print("A pilha vai até a quantidade de pesos, O(n).")
