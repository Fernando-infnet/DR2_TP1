# Exercício 3 - potência recursiva com expoente negativo

chamadas = 0    # uso para comparar a quantidade de chamadas


def power(x, y):
    global chamadas
    chamadas += 1

    # casos base
    if y == 0:
        return 1
    if y == 1:
        return x

    # expoente negativo: x^(-y) é o mesmo que 1 / x^y
    if y < 0:
        return 1 / power(x, -y)

    # calculo a metade uma vez só e reaproveito
    metade = power(x, y // 2)
    if y % 2 == 0:
        return metade * metade
    return metade * metade * x


# versão mais simples, só para comparar
def power_linear(x, y):
    global chamadas
    chamadas += 1
    if y == 0:
        return 1
    if y == 1:
        return x
    if y < 0:
        return 1 / power_linear(x, -y)
    return x * power_linear(x, y - 1)


def contar(funcao, y):
    global chamadas
    chamadas = 0
    funcao(2, y)
    return chamadas


if __name__ == "__main__":
    print("=== Exercício 3 - Potenciação recursiva ===")

    print("\n--- positivos, negativos e zero ---")
    testes = [(2, 10), (3, 5), (2, 0), (7, 1), (2, -3), (5, -1), (-2, 3),
              (-2, 4), (-2, -3), (0, 5), (0, 0), (10, -2)]
    for x, y in testes:
        print(f"power({x}, {y}) = {power(x, y)}   (certo: {x ** y})")
    try:
        power(0, -2)
    except ZeroDivisionError:
        print("power(0, -2) deu ZeroDivisionError, porque seria dividir por zero")

    print("\n--- quantidade de chamadas ---")
    print(f"{'y':>6} {'linear':>8} {'pela metade':>12}")
    for y in [8, 16, 64, 256, 900]:
        print(f"{y:>6} {contar(power_linear, y):>8} {contar(power, y):>12}")

    print(f"\npower(2, 1000000) precisou de {contar(power, 1000000)} chamadas")
    try:
        power_linear(2, 1000000)
    except RecursionError:
        print("power_linear(2, 1000000) deu RecursionError")

    print("\n--- conclusão ---")
    print("Os casos base são y = 0 e y = 1.")
    print("Dividindo o expoente por 2 a complexidade é O(log y); na versão linear é O(y).")
    print("Se eu chamasse power(x, y // 2) duas vezes voltaria a ser O(y), por repetir contas.")
