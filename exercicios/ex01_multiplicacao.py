# Exercício 1 - multiplicação usando só soma

def mult(x, y, nivel=0, mostrar=False):
    # se o y for negativo eu troco o sinal dos dois, o resultado não muda
    if y < 0:
        return mult(-x, -y, nivel, mostrar)

    espaco = "  " * nivel
    if mostrar:
        print(f"{espaco}chamada: mult({x}, {y})")

    # caso base: qualquer número vezes 0 dá 0
    if y == 0:
        if mostrar:
            print(f"{espaco}caso base, retorna 0")
        return 0

    # y + (-1) é o mesmo que y - 1, mas escrito como soma
    parcial = mult(x, y + (-1), nivel + 1, mostrar)
    resultado = x + parcial    # a soma só acontece aqui, na volta
    if mostrar:
        print(f"{espaco}retorno: {x} + {parcial} = {resultado}")
    return resultado


if __name__ == "__main__":
    print("=== Exercício 1 - Multiplicação recursiva por soma ===")

    print("\n--- mult(3, 4) mostrando chamadas e retornos ---")
    print("resultado:", mult(3, 4, mostrar=True))

    print("\n--- testes ---")
    for x, y in [(7, 6), (1, 9), (25, 40), (12, 0), (0, 5), (-3, 4), (3, -4)]:
        print(f"mult({x}, {y}) = {mult(x, y)}   (certo: {x * y})")

    print("\n--- com y muito grande ---")
    try:
        mult(2, 5000)
    except RecursionError:
        print("mult(2, 5000) deu RecursionError: passou do limite de chamadas do Python")

    print("\n--- conclusão ---")
    print("A soma acontece no retorno. Primeiro as chamadas vão empilhando até o y chegar em 0")
    print("e só depois, na volta, cada chamada soma o x.")
    print("São y + 1 chamadas, então o tempo e a memória da pilha são O(y).")
