import random
from clases.base_datos import BaseDatos
from estructuras.lista_doble import ListaDoble
from estructuras.cola import Cola
from estructuras.deque import Deque
from estructuras.pila import Pila
from estructuras.conjunto import Conjunto
from estructuras.arbol_binario import ArbolBinarioBusqueda
from estructuras.ordenamiento import ordenar_insercion


class Reproductor:
    def __init__(self):
        self.biblioteca = ListaDoble()          # todas las canciones (cargadas de la BD)
        self.playlist = ListaDoble()            # lista de reproducción (orden original)
        self.aleatoria = None                   # copia en orden aleatorio; None = modo aleatorio apagado
        self.cola = Cola()                      # 2.3.1 agregar a la cola (FIFO)
        self.siguientes = Deque()               # 2.3.2 agregar a siguiente (prioridad sobre la cola)
        self.favoritos = Conjunto()             # favoritos sin repetidos
        self.historial = Pila()                 # lo último reproducido queda arriba
        self.bst_nombre = ArbolBinarioBusqueda()
        self.bst_artista = ArbolBinarioBusqueda()
        self.bst_album = ArbolBinarioBusqueda()
        self.reproduciendo = None               # canción que suena ahora

    def cargar(self):
        self.biblioteca = BaseDatos().cargar_canciones()
        for c in self.biblioteca.recorrer():
            self.bst_nombre.insertar(c.nombre, c)
            self.bst_artista.insertar(c.artista, c)
            self.bst_album.insertar(c.album, c)
        print(f"Biblioteca cargada: {self.biblioteca.tamano} canciones.")

    # ---------- utilidades ----------
    def _leer_numero(self, mensaje):
        try:
            return int(input(mensaje).strip())
        except ValueError:
            print("Entrada inválida.")
            return None

    def _elegir_cancion(self, lista, titulo):
        if lista is None or lista.is_empty():
            print("No hay canciones para mostrar.")
            return None
        print(f"\n--- {titulo} ---")
        print(lista.mostrar())
        numero = self._leer_numero("Seleccione número (0 para cancelar): ")
        if numero is None or numero == 0:
            return None
        try:
            return lista.obtener(numero - 1)
        except IndexError:
            print("Número fuera de rango.")
            return None

    def _activa(self):
        # La lista que se está reproduciendo: la aleatoria si está encendida, si no la original
        return self.aleatoria if self.aleatoria is not None else self.playlist

    def _bloqueada_por_aleatorio(self):
        if self.aleatoria is not None:
            print("Desactiva la reproducción aleatoria para modificar la lista.")
            return True
        return False

    def _asegurar_playlist(self):
        # Si el usuario no agregó nada: 10 canciones al azar, sin repetir (el Conjunto evita repetidas)
        if self.playlist.is_empty():
            cantidad = min(10, self.biblioteca.tamano)
            elegidas = Conjunto()
            while elegidas.tamano < cantidad:
                cancion = self.biblioteca.obtener(random.randint(0, self.biblioteca.tamano - 1))
                if elegidas.insertar(cancion):
                    self.playlist.agregar(cancion)
            print("La lista de reproducción estaba vacía. Se agregaron 10 canciones aleatorias.")

    def _reproducir(self, cancion):
        self.reproduciendo = cancion
        self.historial.push(cancion)
        print(f"Reproduciendo: {cancion}")

    # ---------- biblioteca y búsqueda ----------
    def mostrar_biblioteca(self):
        print("\n=== BIBLIOTECA ===")
        print(self.biblioteca.mostrar())

    def _pedir_busqueda(self):
        print("\nBuscar por: 1) Nombre  2) Artista  3) Álbum")
        opcion = input("Opción: ").strip()
        if opcion == "1":
            arbol = self.bst_nombre
        elif opcion == "2":
            arbol = self.bst_artista
        elif opcion == "3":
            arbol = self.bst_album
        else:
            print("Opción inválida.")
            return None
        texto = input("Texto a buscar: ").strip()
        if not texto:
            print("Búsqueda vacía.")
            return None
        resultados = arbol.buscar_contiene(texto)
        if resultados.is_empty():
            print("No se encontraron coincidencias.")
            return None
        return resultados

    def buscar_cancion(self):
        resultados = self._pedir_busqueda()
        if resultados is not None:
            print(f"\nSe encontraron {resultados.tamano} coincidencia(s):")
            print(resultados.mostrar())

    # ---------- lista de reproducción ----------
    def agregar_a_playlist(self):
        if self._bloqueada_por_aleatorio():
            return
        cancion = self._elegir_cancion(self._pedir_busqueda(), "Canción a agregar a la lista")
        if cancion is not None:
            self.playlist.agregar(cancion)
            print(f"Agregada: {cancion.nombre}")

    def eliminar_de_playlist(self):
        if self._bloqueada_por_aleatorio():
            return
        if self.playlist.is_empty():
            print("La lista de reproducción está vacía.")
            return
        print("\n" + self.playlist.mostrar())
        numero = self._leer_numero("Número a eliminar (0 cancelar): ")
        if numero is None or numero == 0:
            return
        try:
            eliminada = self.playlist.eliminar(numero - 1)
            print(f"Eliminada: {eliminada.nombre}")
        except IndexError as e:
            print(e)

    def cambiar_orden_playlist(self):
        if self._bloqueada_por_aleatorio():
            return
        if self.playlist.is_empty():
            print("La lista de reproducción está vacía.")
            return
        print("\n" + self.playlist.mostrar())
        origen = self._leer_numero("Posición de la canción a mover (0 cancelar): ")
        if origen is None or origen == 0:
            return
        destino = self._leer_numero("Nueva posición: ")
        if destino is None:
            return
        try:
            self.playlist.mover(origen - 1, destino - 1)
            print("Orden actualizado.\n")
            print(self.playlist.mostrar())
        except IndexError as e:
            print(f"Error: {e}")

    def mostrar_playlist(self):
        self._asegurar_playlist()
        repetir = "ON" if self.playlist.repetir else "OFF"
        aleatorio = "ON" if self.aleatoria is not None else "OFF"
        print(f"\n=== LISTA DE REPRODUCCIÓN (Repetir: {repetir} | Aleatorio: {aleatorio}) ===")
        print(self.playlist.mostrar())
        if self.aleatoria is not None:
            print("=== ORDEN ALEATORIO DE REPRODUCCIÓN ===")
            print(self.aleatoria.mostrar())

    def toggle_repetir(self):
        self.playlist.repetir = not self.playlist.repetir
        if self.aleatoria is not None:
            self.aleatoria.repetir = self.playlist.repetir
        print(f"Repetir lista: {'activado' if self.playlist.repetir else 'desactivado'}")

    # ---------- reproducir ----------
    def seleccionar_para_reproducir(self):
        self._asegurar_playlist()
        activa = self._activa()
        print("\n" + activa.mostrar())
        numero = self._leer_numero("Canción a reproducir (0 cancelar): ")
        if numero is None or numero == 0:
            return
        try:
            self._reproducir(activa.seleccionar(numero - 1))
        except IndexError as e:
            print(e)

    def reproducir_actual(self):
        self._asegurar_playlist()
        if self.reproduciendo is None:
            self._reproducir(self._activa().seleccionar(0))
        else:
            print(f"Reproduciendo: {self.reproduciendo}")

    def siguiente_cancion(self):
        self._asegurar_playlist()
        # Prioridad: 1) "siguiente" (deque)  2) cola  3) lista de reproducción
        if not self.siguientes.is_empty():
            self._reproducir(self.siguientes.quitar_frente())
            return
        if not self.cola.is_empty():
            self._reproducir(self.cola.dequeue())
            return
        activa = self._activa()
        if activa.cancion_actual() is None:
            self._reproducir(activa.seleccionar(0))
            return
        siguiente = activa.siguiente()
        if siguiente is None:
            print("Fin de la lista de reproducción. Activa repetir o selecciona otra canción.")
        else:
            self._reproducir(siguiente)

    def anterior_cancion(self):
        self._asegurar_playlist()
        activa = self._activa()
        if activa.cancion_actual() is None:
            print("Todavía no hay canción en la lista. Usa 'Siguiente' o selecciona una.")
            return
        anterior = activa.anterior()
        if anterior is None:
            print("No hay canción anterior. Activa repetir si quieres volver al final.")
        else:
            self._reproducir(anterior)

    def consultar_actual(self):
        if self.reproduciendo is None:
            print("No hay canción en reproducción.")
        else:
            print(f"Canción actual: {self.reproduciendo}")

    # ---------- cola y siguiente ----------
    def agregar_a_cola(self):
        cancion = self._elegir_cancion(self._pedir_busqueda(), "Agregar a la cola")
        if cancion is not None:
            self.cola.enqueue(cancion)
            print(f"Agregada a la cola: {cancion.nombre}")

    def agregar_a_siguiente(self):
        cancion = self._elegir_cancion(self._pedir_busqueda(), "Agregar a siguiente")
        if cancion is not None:
            self.siguientes.agregar_frente(cancion)
            print(f"Sonará justo después de la actual: {cancion.nombre}")

    def mostrar_cola(self):
        if self.siguientes.is_empty() and self.cola.is_empty():
            print("La cola de reproducción está vacía.")
            return
        print("\n=== ORDEN DE REPRODUCCIÓN PENDIENTE ===")
        if not self.siguientes.is_empty():
            print("-- Siguiente (prioridad) --")
            print(self.siguientes.mostrar())
        if not self.cola.is_empty():
            print("-- Cola --")
            print(self.cola.mostrar())

    # ---------- favoritos ----------
    def _favoritos_como_lista(self):
        lista = ListaDoble()
        for c in self.favoritos.recorrer():
            lista.agregar(c)
        return lista

    def agregar_favorito(self):
        cancion = self._elegir_cancion(self._pedir_busqueda(), "Agregar a favoritos")
        if cancion is not None:
            if self.favoritos.insertar(cancion):
                print(f"Agregada a favoritos: {cancion.nombre}")
            else:
                print("La canción ya está en favoritos.")

    def eliminar_favorito(self):
        cancion = self._elegir_cancion(self._favoritos_como_lista(), "Eliminar de favoritos")
        if cancion is not None and self.favoritos.borrar(cancion):
            print(f"Eliminada de favoritos: {cancion.nombre}")

    def mostrar_favoritos(self):
        if self.favoritos.tamano == 0:
            print("No hay canciones favoritas.")
            return
        print("\n=== FAVORITOS ===")
        print(self._favoritos_como_lista().mostrar())

    def reproducir_favoritos(self):
        favoritas = self._favoritos_como_lista()
        if favoritas.is_empty():
            print("No hay favoritos para reproducir.")
            return
        favoritas.repetir = self.playlist.repetir
        self.playlist = favoritas       # los favoritos pasan a ser la lista de reproducción
        self.aleatoria = None
        self.reproduciendo = None
        print("Favoritos cargados como lista de reproducción. Ve a 'Reproducir'.")

    def favorito_a_cola(self):
        cancion = self._elegir_cancion(self._favoritos_como_lista(), "Favorita a la cola")
        if cancion is not None:
            self.cola.enqueue(cancion)
            print(f"Agregada a la cola: {cancion.nombre}")

    def favorito_a_siguiente(self):
        cancion = self._elegir_cancion(self._favoritos_como_lista(), "Favorita a siguiente")
        if cancion is not None:
            self.siguientes.agregar_frente(cancion)
            print(f"Sonará justo después de la actual: {cancion.nombre}")

    # ---------- historial ----------
    def mostrar_historial(self, limite=None):
        if self.historial.is_empty():
            print("El historial está vacío.")
            return
        titulo = "RECIENTES" if limite is not None else "COMPLETO"
        print(f"\n=== HISTORIAL {titulo} (lo último primero) ===")
        print(self.historial.mostrar(limite))

    def volver_en_historial(self):
        if self.historial.tamano < 2:
            print("No hay una canción anterior en el historial.")
            return
        self.historial.pop()                # quita la que sonó ahora
        anterior = self.historial.pop()     # la de antes; _reproducir la vuelve a registrar
        self._reproducir(anterior)

    # ---------- ordenamiento ----------
    def ordenar_canciones(self):
        print("\nOrdenar biblioteca por: 1) Nombre  2) Artista  3) Duración")
        opcion = input("Opción: ").strip()
        if opcion == "1":
            ordenadas = ordenar_insercion(self.biblioteca, lambda c: c.nombre.lower())
            criterio = "NOMBRE"
        elif opcion == "2":
            ordenadas = ordenar_insercion(self.biblioteca, lambda c: c.artista.lower())
            criterio = "ARTISTA"
        elif opcion == "3":
            ordenadas = ordenar_insercion(self.biblioteca, lambda c: c.duracion)
            criterio = "DURACIÓN"
        else:
            print("Opción inválida.")
            return
        print(f"\n=== BIBLIOTECA ORDENADA POR {criterio} ===")
        print(ordenadas.mostrar())

    # ---------- aleatorio ----------
    def toggle_aleatorio(self):
        if self.aleatoria is None:
            self._asegurar_playlist()
            copia = ListaDoble()
            for c in self.playlist.recorrer():
                # insertar en una posición al azar entre 0 y el tamaño actual = mezcla uniforme
                copia.insertar(random.randint(0, copia.tamano), c)
            copia.repetir = self.playlist.repetir
            self.aleatoria = copia
            print("Reproducción aleatoria activada. La lista original no se modificó.")
        else:
            self.aleatoria = None
            print("Reproducción aleatoria desactivada. Se usa el orden original.")
