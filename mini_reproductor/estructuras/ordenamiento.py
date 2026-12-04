from .lista_doble import ListaDoble


def ordenar_insercion(lista, clave):

    ordenada = ListaDoble()
    for cancion in lista.recorrer():
        posicion = 0
        for existente in ordenada.recorrer():
            if clave(existente) <= clave(cancion):
                posicion += 1
            else:
                break
        ordenada.insertar(posicion, cancion)
    return ordenada
