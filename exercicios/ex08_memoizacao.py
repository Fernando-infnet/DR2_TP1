# Exercício 8 - mochila com programação dinâmica (memoização)
import time

import ex06_mochila as mochila
from ex07_complexidade import pior_caso


def knapsack_memo(target, weights, index=0, memo=None):
    if memo is None:
        memo = {}    # guarda o que já foi calculado

    # conto a chamada igual no exercício 6, para a comparação ser justa
    chave = (target, index)
    mochila.contagem[chave] = mochila.contagem.get(chave, 0) + 1

    # mesmos casos base do exercício 6
    if target == 0:
        return [[]]
    if target < 0 or index == len(weights):
        return []

    # se já calculei esse (target, index), só devolvo
    if chave in memo:
        return memo[chave]

    peso = weights[index]
    combinacoes = []
    for c in knapsack_memo(target - peso, weights, index + 1, memo):
        combinacoes.append([peso] + c)
    combinacoes += knapsack_memo(target, weights, index + 1, memo)

    memo[chave] = combinacoes    # guarda antes de devolver
    return combinacoes


def medir(funcao, alvo, pesos):
    mochila.contagem.clear()
    inicio = time.perf_counter()
    funcao(alvo, pesos)
    tempo = (time.perf_counter() - inicio) * 1000
    return sum(mochila.contagem.values()), tempo


if __name__ == "__main__":
    print("=== Exercício 8 - Programação dinâmica ===")

    print("\n--- as duas versões dão a mesma resposta? ---")
    for alvo, pesos in [(20, [11, 8, 7, 6, 5]), (10, [1, 2, 3, 4, 5, 6])]:
        print(f"knapsack({alvo}, {pesos}):", mochila.knapsack(alvo, pesos) == knapsack_memo(alvo, pesos))

    print("\n--- chamadas e tempo (mesmos casos do exercício 7) ---")
    print(f"{'n':>3} {'sem memo':>9} {'com memo':>9} {'vezes menos':>12} {'tempo sem':>12} {'tempo com':>12}")
    for n in [4, 8, 12, 16, 20]:
        alvo, pesos = pior_caso(n)
        sem, tempo_sem = medir(mochila.knapsack, alvo, pesos)
        com, tempo_com = medir(knapsack_memo, alvo, pesos)
        print(f"{n:>3} {sem:>9} {com:>9} {sem / com:>11.0f}x "
              f"{f'{tempo_sem:.2f} ms':>12} {f'{tempo_com:.2f} ms':>12}")

    print("\n--- quando não ajuda: pesos 1, 2, 4, 8... (nenhuma soma se repete) ---")
    pesos = [2 ** i for i in range(14)]
    sem, _ = medir(mochila.knapsack, 100000, pesos)
    com, _ = medir(knapsack_memo, 100000, pesos)
    print(f"sem memo: {sem} chamadas   com memo: {com} chamadas")

    print("\n--- conclusão ---")
    print("Guardando cada (target, index) as chamadas caem de O(2^n) para O(n * alvo).")
    print("Gasta mais memória, e listar todas as soluções continua custando conforme a quantidade.")
