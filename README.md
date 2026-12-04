# Rokola - Mini reproductor de música

Aplicación de consola para administrar una biblioteca musical, listas de reproducción, favoritos, historial y cola de reproducción. Incluye implementaciones propias de estructuras de datos.

## Requisitos

- Python 3

## Ejecución

Desde la raíz del repositorio:

```powershell
cd mini_reproductor
python main.py
```

La aplicación usa la base de datos SQLite incluida en `mini_reproductor/base_de_datos/canciones.db`. Para regenerarla con los datos de ejemplo:

```powershell
cd mini_reproductor/base_de_datos
python crear_bd.py
```
