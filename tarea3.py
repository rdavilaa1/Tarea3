import csv
from graphviz import Digraph

# Nodo del Árbol
class Nodo:
    def __init__(self, valor):
        self.valor = valor
        self.izq = None
        self.der = None

# ABB
class ABB:
    def __init__(self):
        self.raiz = None

    # Insertar
    def insertar(self, valor):
        self.raiz = self._insertar(self.raiz, valor)

    def _insertar(self, nodo, valor):
        if nodo is None:
            return Nodo(valor)
        if valor < nodo.valor:
            nodo.izq = self._insertar(nodo.izq, valor)
        elif valor > nodo.valor:
            nodo.der = self._insertar(nodo.der, valor)
        return nodo

    # Buscar
    def buscar(self, valor):
        return self._buscar(self.raiz, valor)

    def _buscar(self, nodo, valor):
        if nodo is None:
            return False
        if nodo.valor == valor:
            return True
        elif valor < nodo.valor:
            return self._buscar(nodo.izq, valor)
        else:
            return self._buscar(nodo.der, valor)

    # Eliminar
    def eliminar(self, valor):
        self.raiz = self._eliminar(self.raiz, valor)

    def _eliminar(self, nodo, valor):
        if nodo is None:
            return nodo

        if valor < nodo.valor:
            nodo.izq = self._eliminar(nodo.izq, valor)
        elif valor > nodo.valor:
            nodo.der = self._eliminar(nodo.der, valor)
        else:
            # Caso 1: sin hijos
            if nodo.izq is None and nodo.der is None:
                return None
            # Caso 2: un hijo
            if nodo.izq is None:
                return nodo.der
            if nodo.der is None:
                return nodo.izq
            # Caso 3: dos hijos
            min_mayor = self._minimo(nodo.der)
            nodo.valor = min_mayor.valor
            nodo.der = self._eliminar(nodo.der, min_mayor.valor)

        return nodo

    def _minimo(self, nodo):
        while nodo.izq is not None:
            nodo = nodo.izq
        return nodo

    # inorder
    def inorder(self):
        resultado = []
        self._inorder(self.raiz, resultado)
        return resultado

    def _inorder(self, nodo, resultado):
        if nodo:
            self._inorder(nodo.izq, resultado)
            resultado.append(nodo.valor)
            self._inorder(nodo.der, resultado)

    # Graphviz
    def graficar(self):
        dot = Digraph()

        def agregar_nodos(nodo):
            if nodo:
                dot.node(str(nodo.valor))
                if nodo.izq:
                    dot.edge(str(nodo.valor), str(nodo.izq.valor))
                    agregar_nodos(nodo.izq)
                if nodo.der:
                    dot.edge(str(nodo.valor), str(nodo.der.valor))
                    agregar_nodos(nodo.der)

        agregar_nodos(self.raiz)
        dot.render("arbol_binario", format="png", view=True)

# Cargar CSV
def cargar_csv(ruta, arbol):
    try:
        with open(ruta, newline='') as archivo:
            lector = csv.reader(archivo)
            for fila in lector:
                for valor in fila:
                    arbol.insertar(int(valor))
        print("Datos cargados correctamente.")
    except Exception as e:
        print("Error al cargar archivo:", e)

# Menú
def menu():
    arbol = ABB()

    while True:
        print("\n--- MENÚ ABB ---")
        print("1. Insertar")
        print("2. Buscar")
        print("3. Eliminar")
        print("4. Cargar desde CSV")
        print("5. Mostrar en orden")
        print("6. Graficar")
        print("7. Salir")

        opcion = input("Seleccione una opción: ")

        if opcion == "1":
            valor = int(input("Ingrese número: "))
            arbol.insertar(valor)

        elif opcion == "2":
            valor = int(input("Buscar número: "))
            encontrado = arbol.buscar(valor)
            print("Encontrado" if encontrado else "No encontrado")

        elif opcion == "3":
            valor = int(input("Eliminar número: "))
            arbol.eliminar(valor)

        elif opcion == "4":
            ruta = input("Ruta del archivo CSV: ")
            cargar_csv(ruta, arbol)

        elif opcion == "5":
            print("Árbol en orden:", arbol.inorder())

        elif opcion == "6":
            arbol.graficar()

        elif opcion == "7":
            break

        else:
            print("Opción inválida")

if __name__ == "__main__":
    menu()