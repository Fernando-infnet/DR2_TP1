# Exercício 5 - combinações de times
from math import comb


def teams(candidates, k):
    # caso base: o time já está completo
    if k == 0:
        return [""]
    # caso base: não tem candidato suficiente
    if k < 0 or len(candidates) < k:
        return []

    primeiro = candidates[0]
    resto = candidates[1:].replace(primeiro, "")    # tira letra repetida

    times = []
    # opção 1: o primeiro entra no time
    for t in teams(resto, k - 1):
        times.append(primeiro + t)
    # opção 2: o primeiro fica de fora
    times += teams(resto, k)
    return times


if __name__ == "__main__":
    print("=== Exercício 5 - Combinações (times) ===")

    print("\n--- teams('ABCDE', k) ---")
    for k in range(7):
        times = teams("ABCDE", k)
        print(f"k = {k}: {len(times)} time(s), fórmula C(5, {k}) = {comb(5, k)}")
        print("   ", times)

    print("\n--- com letras repetidas ---")
    print("teams('AABBC', 2) =", teams("AABBC", 2))

    print("\n--- crescimento com k = metade ---")
    for n in [6, 10, 14, 18]:
        total = len(teams("ABCDEFGHIJKLMNOPQR"[:n], n // 2))
        print(f"n = {n}: {total} times")

    print("\n--- conclusão ---")
    print("Não repete porque cada pessoa é decidida uma vez só (entra ou não entra),")
    print("então nunca aparece AB e BA.")
    print("São até O(2^n) chamadas e a saída cresce com C(n, k).")
