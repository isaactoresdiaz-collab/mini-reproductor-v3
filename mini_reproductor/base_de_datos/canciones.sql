CREATE TABLE canciones (
    id INT NOT NULL PRIMARY KEY,
    nombre VARCHAR(150) NOT NULL,
    artista VARCHAR(150) NOT NULL,
    album VARCHAR(150) NOT NULL,
    genero VARCHAR(100) NOT NULL,
    duracion INT NOT NULL
);

INSERT INTO canciones
(id, nombre, artista, album, genero, duracion)
VALUES
(1, 'Viento', 'Caifanes', 'Caifanes', 'Rock alternativo', 238),
(2, 'Volveré A Amar', 'Valentín Elizalde', 'Volveré a Amar', 'Regional mexicano', 244),
(3, 'Afuera', 'Caifanes', 'El Nervio del Volcán', 'Rock alternativo', 289),
(4, 'Oye Mi Amor', 'Maná', '¿Dónde Jugarán los Niños?', 'Rock latino', 270),
(5, 'Soñé', 'Zoé', 'Reptilectric', 'Rock alternativo', 198),
(6, 'Azul', 'Zoé', 'Aztlán', 'Rock alternativo', 194),
(7, 'Frances Limón', 'Los Enanitos Verdes', 'Big Bang', 'Rock en español', 318),
(8, 'Te Quiero', 'Hombres G', 'La cagaste... Burt Lancaster', 'Pop rock', 227),
(9, 'Mi Historia Entre Tus Dedos', 'Gianluca Grignani', 'Destinazione Paradiso', 'Pop rock', 307),
(10, 'La Célula Que Explota', 'Caifanes', 'El Diablito', 'Rock alternativo', 230),
(11, 'Me Voy', 'Julieta Venegas', 'Sí', 'Pop latino', 186),
(12, 'Nada Personal', 'Soda Stereo', 'Nada Personal', 'Rock en español', 292),
(13, 'Azul', 'Cristian Castro', 'Azul', 'Pop latino', 246),
(14, 'Voy', 'Bomba Estéreo', 'Amanecer', 'Electropop', 196),
(15, 'Eres', 'Café Tacvba', 'Cuatro Caminos', 'Rock alternativo', 223),
(16, 'Lamento Boliviano', 'Los Enanitos Verdes', 'Big Bang', 'Rock en español', 218),
(17, 'Persiana Americana', 'Soda Stereo', 'Signos', 'Rock en español', 274),
(18, 'Rayando el Sol', 'Maná', 'Falta Amor', 'Rock latino', 276),
(19, 'La Flaca', 'Jarabe de Palo', 'La Flaca', 'Rock latino', 240),
(20, 'Devuélveme a Mi Chica', 'Hombres G', 'Hombres G', 'Pop rock', 210),
(21, 'Mientes', 'Camila', 'Dejarte de Amar', 'Pop latino', 210),
(22, 'Rosas', 'La Oreja de Van Gogh', 'Lo Que Te Conté Mientras Te Hacías la Dormida', 'Pop rock', 218),
(23, 'Entra en Mi Vida', 'Sin Bandera', 'Sin Bandera', 'Pop latino', 234),
(24, 'Kilómetros', 'Sin Bandera', 'Sin Bandera', 'Pop latino', 238),
(25, 'Colgando en Tus Manos', 'Carlos Baute', 'De Mi Puño y Letra', 'Pop latino', 230),
(26, 'Me Rehúso', 'Danny Ocean', '54+1', 'Pop latino', 205),
(27, 'Andar Conmigo', 'Julieta Venegas', 'Sí', 'Pop latino', 197),
(28, 'Limón y Sal', 'Julieta Venegas', 'Limón y Sal', 'Pop latino', 214),
(29, 'No Me Doy por Vencido', 'Luis Fonsi', 'Palabras del Silencio', 'Pop latino', 225),
(30, 'Azul', 'J Balvin', 'Colores', 'Reggaeton', 205);
