# Exercício 4 - percorrer pastas usando recursão
# uso: python3 exercicios/ex04_diretorios.py [pasta]
import os
import sys


def percorrer(caminho, nivel=0):
    espaco = "    " * nivel
    nome = os.path.basename(caminho)

    # caso base: se é arquivo (ou atalho) só mostro o nome e não desço
    if os.path.islink(caminho) or not os.path.isdir(caminho):
        print(f"{espaco}{nome}  (nível {nivel})")
        return

    print(f"{espaco}{nome}/  (nível {nivel})")
    try:
        itens = sorted(os.listdir(caminho))    # lista só o que está nesta pasta
    except PermissionError:
        print(f"{espaco}    sem permissão para abrir")
        return

    # pasta vazia não entra no for, então também para aqui
    for item in itens:
        percorrer(os.path.join(caminho, item), nivel + 1)


if __name__ == "__main__":
    print("=== Exercício 4 - Navegação recursiva em diretórios ===")

    if len(sys.argv) > 1:
        pasta = sys.argv[1]
    else:
        pasta = os.path.join(os.path.dirname(__file__), "..", "dados", "arvore_exemplo")

    print(f"\n--- pasta: {os.path.relpath(pasta)} ---")
    percorrer(os.path.realpath(pasta))

    print("\n--- conclusão ---")
    print("Não usei os.walk: o os.listdir lê uma pasta só e a própria função entra nas subpastas.")
    print("Cada arquivo ou pasta é visitado uma vez, O(N), e a pilha cresce com a profundidade.")
