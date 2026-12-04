from .nodo_doble import NodoDoble

class ListaDoble:
    def __init__(self):
        self.cabeza = None
        self.final = None
        self.actual = None
        self.repetir = False
        self.tamano = 0

    def is_empty(self):
        return self.cabeza is None

    def agregar(self, cancion):
        nuevo_nodo = NodoDoble(cancion)
        if self.is_empty():
            self.cabeza = nuevo_nodo
            self.final = nuevo_nodo
        else:
            self.final.siguiente = nuevo_nodo
            nuevo_nodo.anterior = self.final
            self.final = nuevo_nodo
        self.tamano += 1

    def mostrar(self):
        texto = ""
        nodo = self.cabeza
        posicion = 1
        while nodo is not None:
            marcador = " <- actual" if nodo == self.actual else ""
            texto += f"{posicion}. {nodo.dato}{marcador}\n"
            nodo = nodo.siguiente
            posicion += 1
        return texto

    def eliminar(self, i):
        if self.is_empty():
            raise IndexError("La lista está vacía. No se puede eliminar ningún elemento.")
        if i < 0:
            raise IndexError("El índice no puede ser negativo.")
        nodo = self.cabeza
        posicion = 0
        while nodo is not None and posicion < i:
            nodo = nodo.siguiente
            posicion += 1
        if nodo is None:
            raise IndexError("Índice fuera de rango.")
        if nodo.anterior is not None:
            nodo.anterior.siguiente = nodo.siguiente
        else:
            self.cabeza = nodo.siguiente
        if nodo.siguiente is not None:
            nodo.siguiente.anterior = nodo.anterior
        else:
            self.final = nodo.anterior
        if self.actual == nodo:
            self.actual = nodo.siguiente if nodo.siguiente is not None else nodo.anterior
        self.tamano -= 1
        return nodo.dato

    def seleccionar(self, i):
        if self.is_empty():
            raise IndexError("La lista está vacía. No se puede seleccionar ningún elemento.")
        if i < 0:
            raise IndexError("El índice no puede ser negativo.")
        nodo = self.cabeza
        posicion = 0
        while nodo is not None and posicion < i:
            nodo = nodo.siguiente
            posicion += 1
        if nodo is None:
            raise IndexError("Índice fuera de rango.")
        self.actual = nodo
        return nodo.dato

    def cancion_actual(self):
        if self.actual is None:
            return None
        return self.actual.dato

    def siguiente(self):
        if self.actual is None:
            raise IndexError("No hay canción seleccionada actualmente.")
        if self.actual.siguiente is not None:
            self.actual = self.actual.siguiente
            return self.actual.dato
        if self.repetir:
            self.actual = self.cabeza
            return self.actual.dato
        return None

    def anterior(self):
        if self.actual is None:
            raise IndexError("No hay canción seleccionada actualmente.")
        if self.actual.anterior is not None:
            self.actual = self.actual.anterior
            return self.actual.dato
        if self.repetir:
            self.actual = self.final
            return self.actual.dato
        return None

    def insertar(self, i, cancion):
        if i < 0:
            raise IndexError("El índice no puede ser negativo.")
        nuevo_nodo = NodoDoble(cancion)
        if i == 0:
            if self.is_empty():
                self.cabeza = nuevo_nodo
                self.final = nuevo_nodo
            else:
                nuevo_nodo.siguiente = self.cabeza
                self.cabeza.anterior = nuevo_nodo
                self.cabeza = nuevo_nodo
            self.tamano += 1
            return
        nodo = self.cabeza
        posicion = 0
        while nodo is not None and posicion < i - 1:
            nodo = nodo.siguiente
            posicion += 1
        if nodo is None:
            raise IndexError("Índice fuera de rango.")
        nuevo_nodo.siguiente = nodo.siguiente
        nuevo_nodo.anterior = nodo
        if nodo.siguiente is not None:
            nodo.siguiente.anterior = nuevo_nodo
        else:
            self.final = nuevo_nodo
        nodo.siguiente = nuevo_nodo
        self.tamano += 1

    def mover(self, origen, destino):
        cancion = self.eliminar(origen)
        try:
            self.insertar(destino, cancion)
        except IndexError:
            self.insertar(origen, cancion)
            raise

    def obtener(self, i):
        if i < 0 or i >= self.tamano:
            raise IndexError("Índice fuera de rango.")
        nodo = self.cabeza
        for _ in range(i):
            nodo = nodo.siguiente
        return nodo.dato

    def recorrer(self):
        nodo = self.cabeza
        while nodo is not None:
            yield nodo.dato
            nodo = nodo.siguiente
