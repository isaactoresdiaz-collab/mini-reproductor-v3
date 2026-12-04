from clases.reproductor import Reproductor


def mostrar_menu():
    print("\n=========================================")
    print("  ROKOLA - Mini Reproductor de Música")
    print("=========================================")
    print("1. Mostrar biblioteca")
    print("2. Buscar canción")
    print("3. Agregar canción a la lista de reproducción")
    print("4. Mostrar lista de reproducción")
    print("5. Reproducir")
    print("6. Agregar a cola")
    print("7. Agregar a siguiente (inmediato)")
    print("8. Favoritos")
    print("9. Historial")
    print("10. Ordenar canciones")
    print("11. Reproducción aleatoria (activar/desactivar)")
    print("12. Eliminar de la lista de reproducción")
    print("13. Cambiar orden de la lista de reproducción")
    print("14. Mostrar cola")
    print("0. Salir")


def menu_reproducir(reproductor):
    while True:
        print("\n--- REPRODUCIR ---")
        print("1. Seleccionar una canción de la lista")
        print("2. Reproducir canción actual")
        print("3. Siguiente canción")
        print("4. Canción anterior")
        print("5. Consultar canción actual")
        print("6. Activar/desactivar repetir lista")
        print("0. Volver")
        op = input("Opción: ").strip()
        if op == "1":
            reproductor.seleccionar_para_reproducir()
        elif op == "2":
            reproductor.reproducir_actual()
        elif op == "3":
            reproductor.siguiente_cancion()
        elif op == "4":
            reproductor.anterior_cancion()
        elif op == "5":
            reproductor.consultar_actual()
        elif op == "6":
            reproductor.toggle_repetir()
        elif op == "0":
            break
        else:
            print("Opción inválida.")


def menu_favoritos(reproductor):
    while True:
        print("\n--- FAVORITOS ---")
        print("1. Agregar a favoritos")
        print("2. Eliminar de favoritos")
        print("3. Mostrar favoritos")
        print("4. Reproducir favoritos (como lista de reproducción)")
        print("5. Agregar una favorita a la cola")
        print("6. Agregar una favorita a siguiente")
        print("0. Volver")
        op = input("Opción: ").strip()
        if op == "1":
            reproductor.agregar_favorito()
        elif op == "2":
            reproductor.eliminar_favorito()
        elif op == "3":
            reproductor.mostrar_favoritos()
        elif op == "4":
            reproductor.reproducir_favoritos()
        elif op == "5":
            reproductor.favorito_a_cola()
        elif op == "6":
            reproductor.favorito_a_siguiente()
        elif op == "0":
            break
        else:
            print("Opción inválida.")


def menu_historial(reproductor):
    while True:
        print("\n--- HISTORIAL ---")
        print("1. Ver canciones recientes (últimas 5)")
        print("2. Ver historial completo")
        print("3. Volver a la canción anterior del historial")
        print("0. Volver")
        op = input("Opción: ").strip()
        if op == "1":
            reproductor.mostrar_historial(5)
        elif op == "2":
            reproductor.mostrar_historial()
        elif op == "3":
            reproductor.volver_en_historial()
        elif op == "0":
            break
        else:
            print("Opción inválida.")


def main():
    reproductor = Reproductor()
    reproductor.cargar()

    while True:
        mostrar_menu()
        op = input("Seleccione una opción: ").strip()
        if op == "1":
            reproductor.mostrar_biblioteca()
        elif op == "2":
            reproductor.buscar_cancion()
        elif op == "3":
            reproductor.agregar_a_playlist()
        elif op == "4":
            reproductor.mostrar_playlist()
        elif op == "5":
            menu_reproducir(reproductor)
        elif op == "6":
            reproductor.agregar_a_cola()
        elif op == "7":
            reproductor.agregar_a_siguiente()
        elif op == "8":
            menu_favoritos(reproductor)
        elif op == "9":
            menu_historial(reproductor)
        elif op == "10":
            reproductor.ordenar_canciones()
        elif op == "11":
            reproductor.toggle_aleatorio()
        elif op == "12":
            reproductor.eliminar_de_playlist()
        elif op == "13":
            reproductor.cambiar_orden_playlist()
        elif op == "14":
            reproductor.mostrar_cola()
        elif op == "0":
            print("Hasta luego.")
            break
        else:
            print("Opción inválida.")


if __name__ == "__main__":
    main()
    