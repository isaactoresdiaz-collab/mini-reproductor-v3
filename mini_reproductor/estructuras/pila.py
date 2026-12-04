from .nodo import Nodo


class Pila:
    def __init__(self):
        self.cima = None
        self.tamano = 0

    def is_empty(self):
        return self.cima is None

    def push(self, dato):
        nuevo_nodo = Nodo(dato)
        nuevo_nodo.siguiente = self.cima
        self.cima = nuevo_nodo
        self.tamano += 1

    def pop(self):
        if self.is_empty():
            raise IndexError("La pila está vacía. No se puede hacer pop.")
        dato = self.cima.dato
        self.cima = self.cima.siguiente
        self.tamano -= 1
        return dato

    def mostrar(self, limite=None):
        texto = ""
        nodo = self.cima
        i = 1
        while nodo is not None and (limite is None or i <= limite):
            texto += f"{i}. {nodo.dato}\n"
            nodo = nodo.siguiente
            i += 1
        return texto
