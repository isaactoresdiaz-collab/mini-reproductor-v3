# Rokola - Mini reproductor de música

Aplicación de consola para administrar una biblioteca musical, listas de reproducción, favoritos, historial y cola de reproducción. Incluye implementaciones propias de estructuras de datos.

## Requisitos

- Python 3

## Ejecución

Desde la carpeta del proyecto:

```powershell
python main.py
```

La aplicación usa la base de datos SQLite incluida en `base_de_datos/canciones.db`. Para regenerarla con los datos de ejemplo:

```powershell
cd base_de_datos
python crear_bd.py
```
