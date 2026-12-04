from .lista_doble import ListaDoble


class NodoBST:
    def __init__(self, clave, cancion):
        self.clave = clave               
        self.canciones = ListaDoble()    
        self.canciones.agregar(cancion)
        self.izquierdo = None
        self.derecho = None


class ArbolBinarioBusqueda:
    def __init__(self):
        self.raiz = None

    def insertar(self, clave, cancion):
        clave = clave.lower()
        if self.raiz is None:
            self.raiz = NodoBST(clave, cancion)
        else:
            self._insertar(self.raiz, clave, cancion)

    def _insertar(self, nodo, clave, cancion):
        if clave == nodo.clave:
            nodo.canciones.agregar(cancion)   
        elif clave < nodo.clave:
            if nodo.izquierdo is None:
                nodo.izquierdo = NodoBST(clave, cancion)
            else:
                self._insertar(nodo.izquierdo, clave, cancion)
        else:
            if nodo.derecho is None:
                nodo.derecho = NodoBST(clave, cancion)
            else:
                self._insertar(nodo.derecho, clave, cancion)

    def buscar_contiene(self, texto):
        resultados = ListaDoble()
        self._buscar_contiene(self.raiz, texto.lower(), resultados)
        return resultados

    def _buscar_contiene(self, nodo, texto, resultados):
        if nodo is None:
            return
        self._buscar_contiene(nodo.izquierdo, texto, resultados)
        if texto in nodo.clave:
            for cancion in nodo.canciones.recorrer():
                resultados.agregar(cancion)
        self._buscar_contiene(nodo.derecho, texto, resultados)
