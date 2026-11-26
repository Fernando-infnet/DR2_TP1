# Exercício 2 - fatoração recursiva
from math import isqrt, prod


def factor(x, lowest=2):
    # casos especiais
    if x == 0:
        return [0]    # 0 não tem fatores primos, então devolvo [0]
    if x < 0:
        return [-1] + factor(-x, lowest)    # separo o sinal

    # caso base
    if x == 1:
        return []

    if lowest < 2:
        lowest = 2    # se dividisse por 1 nunca ia parar

    # só preciso procurar divisor até a raiz de x
    for d in range(lowest, isqrt(x) + 1):
        if x % d == 0:
            return [d] + factor(x // d, d)

    # caso base: não achou divisor, então x é primo
    return [x]


if __name__ == "__main__":
    print("=== Exercício 2 - Fatoração recursiva ===")

    print("\n--- casos especiais: 0, 1 e negativos ---")
    for x in [0, 1, -1, -7, -360]:
        print(f"factor({x}) = {factor(x)}")

    print("\n--- números primos ---")
    for x in [2, 3, 97, 7919, 999983]:
        print(f"factor({x}) = {factor(x)}")

    print("\n--- números compostos ---")
    for x in [4, 49, 100, 360, 1024, 999999, 600851475143]:
        print(f"factor({x}) = {factor(x)}")

    print("\n--- começando a busca em outro divisor ---")
    print("factor(35, 5) =", factor(35, 5))

    print("\n--- conferindo: multiplicar os fatores volta no número? ---")
    print("de -1000 até 1000:", all(prod(factor(n)) == n for n in range(-1000, 1001)))

    print("\n--- conclusão ---")
    print("Se não existe divisor até a raiz de x, o número é primo.")
    print("O pior caso é quando x é primo: testa até a raiz, O(raiz de x).")
    print("A recursão só acontece quando acha um fator, então a pilha é O(log x).")
