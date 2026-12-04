from .nodo_doble import NodoDoble


class Deque:
    def __init__(self):
        self.frente = None
        self.final = None

    def is_empty(self):
        return self.frente is None

    def agregar_frente(self, dato):
        nuevo_nodo = NodoDoble(dato)
        if self.is_empty():
            self.final = nuevo_nodo
        else:
            nuevo_nodo.siguiente = self.frente
            self.frente.anterior = nuevo_nodo
        self.frente = nuevo_nodo

    def quitar_frente(self):
        if self.is_empty():
            raise IndexError("El deque está vacío. No se puede quitar del frente.")
        dato = self.frente.dato
        self.frente = self.frente.siguiente
        if self.frente is not None:
            self.frente.anterior = None
        else:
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
