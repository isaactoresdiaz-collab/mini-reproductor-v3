from .nodo import Nodo


class Cola:
    def __init__(self):
        self.frente = None
        self.final = None

    def is_empty(self):
        return self.frente is None

    def enqueue(self, dato):
        nuevo_nodo = Nodo(dato)
        if self.is_empty():
            self.frente = nuevo_nodo
        else:
            self.final.siguiente = nuevo_nodo
        self.final = nuevo_nodo

    def dequeue(self):
        if self.is_empty():
            raise IndexError("La cola está vacía. No se puede hacer dequeue.")
        dato = self.frente.dato
        self.frente = self.frente.siguiente
        if self.frente is None:
            self.final = None
        return dato

    def mostrar(self):
        texto = ""
        nodo = self.frente
        i = 1
        while nodo is not None:
            texto += f"{i}. {nodo.dato}\n"
            nodo = nodo.siguiente
            i += 1
        return texto
