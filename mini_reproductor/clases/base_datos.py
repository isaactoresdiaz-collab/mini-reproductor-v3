import sqlite3
import os
from clases.Cancion import Cancion
from estructuras.lista_doble import ListaDoble


class BaseDatos:
    def __init__(self, ruta=None):
        if ruta is None:
            base = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
            ruta = os.path.join(base, "base_de_datos", "canciones.db")
        self.ruta = ruta

    def cargar_canciones(self):
        conexion = sqlite3.connect(self.ruta)
        filas = conexion.execute("SELECT id, nombre, artista, album, genero, duracion FROM canciones").fetchall()
        conexion.close()
        canciones = ListaDoble()
        for fila in filas:
            canciones.agregar(Cancion(*fila))
        return canciones
