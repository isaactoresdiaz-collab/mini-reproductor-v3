import sqlite3


with open("canciones.sql", "r", encoding="utf-8") as archivo_sql:
    sql = archivo_sql.read()

conexion = sqlite3.connect("canciones.db")
conexion.execute("DROP TABLE IF EXISTS canciones")
conexion.executescript(sql)
conexion.commit()
conexion.close()

print("Base de datos creada")
