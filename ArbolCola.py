from collections import deque

class Nodo:
    def __init__(self, valor):
        self.valor = valor
        self.izquierda = None
        self.derecha = None


def imprimir_arbol(nodo, nivel=0, prefijo="Raiz: "):
    if nodo is not None:
        print("   " * nivel + prefijo + str(nodo.valor))
        imprimir_arbol(nodo.izquierda, nivel + 1, "Izquierda: ")
        imprimir_arbol(nodo.derecha, nivel + 1, "Derecha: ")


raiz = Nodo(1)
cola = deque([raiz])

while cola:
    actual = cola[0]
    opcion = input(f"Nodo actual[{actual.valor}] - ¿Agregar (i)zquierdo, (d)erecho, "
                   "(s)iguiente nodo o (t)erminar? : ").lower()

    if opcion == "i":
        valor = input("Valor para el hijo izquierdo: ")
        actual.izquierda = Nodo(valor)
        cola.append(actual.izquierda)

    elif opcion == "d":
        valor = input("Valor para el hijo derecho: ")
        actual.derecha = Nodo(valor)
        cola.append(actual.derecha)

    elif opcion == "s":
        cola.popleft()

    elif opcion == "t":
        break

print("\nArbol final:")
imprimir_arbol(raiz)
