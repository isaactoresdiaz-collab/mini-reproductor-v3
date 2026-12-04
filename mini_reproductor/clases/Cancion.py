class Cancion:
    def __init__(self, id, nombre, artista, album, genero, duracion):
        self.id = id
        self.nombre = nombre
        self.artista = artista
        self.album = album
        self.genero = genero
        self.duracion = duracion

    def duracion_formateada(self):
        minutos = self.duracion // 60
        segundos = self.duracion % 60
        return f"{minutos}:{segundos:02d}"

    def __str__(self):
        return f"[{self.id}] {self.nombre} - {self.artista} | {self.album} | {self.genero} | {self.duracion_formateada()}"
