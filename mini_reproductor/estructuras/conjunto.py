from .nodo import Nodo


class Conjunto:
    """Conjunto de canciones sin repetidos. Dos canciones son la misma si tienen el mismo id."""

    def __init__(self):
        self.cabeza = None
        self.tamano = 0

    def buscar(self, cancion):
        nodo = self.cabeza
        while nodo is not None:
            if nodo.dato.id == cancion.id:
                return True
            nodo = nodo.siguiente
        return False

    def insertar(self, cancion):
        if self.buscar(cancion):
            return False
        nuevo_nodo = Nodo(cancion)
        nuevo_nodo.siguiente = self.cabeza
        self.cabeza = nuevo_nodo
        self.tamano += 1
        return True

    def borrar(self, cancion):
        anterior = None
        nodo = self.cabeza
        while nodo is not None:
            if nodo.dato.id == cancion.id:
                if anterior is None:
                    self.cabeza = nodo.siguiente
                else:
                    anterior.siguiente = nodo.siguiente
                self.tamano -= 1
                return True
            anterior = nodo
            nodo = nodo.siguiente
        return False

    def recorrer(self):
        nodo = self.cabeza
        while nodo is not None:
            yield nodo.dato
            nodo = nodo.siguiente
