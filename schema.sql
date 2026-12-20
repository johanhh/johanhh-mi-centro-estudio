-- =====================================================================
-- schema.sql: la estructura de la base de datos de "Mi centro de estudio"
-- =====================================================================
-- Este archivo lo lee db.py la primera vez que se abre la app.
-- "IF NOT EXISTS" hace que se pueda ejecutar muchas veces sin borrar nada:
-- si la tabla ya existe, SQLite simplemente la deja quieta.
--
-- Sobre las fechas: SQLite no tiene un tipo DATE propio, así que las
-- guardamos como TEXT en formato ISO, por ejemplo '2026-12-20T15:30:00'.
-- Ese formato se puede ordenar como texto y SQLite lo entiende en
-- funciones como date() y strftime().
--
-- Sobre los ids de los temas: los temas del curso tienen ids de texto
-- como 's1-var' (nivel s1, tema "var"). Los temas que tú agregas tienen
-- ids como 'p3' (p de "propio" + el número de la tabla temas_propios).
-- =====================================================================


-- Estado de cada tema: pendiente, estudiando o dominado.
-- tema_id es PRIMARY KEY porque cada tema tiene UN solo estado.
-- Si un tema no tiene fila aquí, la app lo trata como 'pend'.
CREATE TABLE IF NOT EXISTS temas_estado (
    tema_id     TEXT PRIMARY KEY,
    estado      TEXT NOT NULL CHECK (estado IN ('pend', 'est', 'dom')),
    actualizado TEXT NOT NULL
);

-- Comentarios: un tema puede tener MUCHOS comentarios (relación 1 a muchos),
-- por eso van en su propia tabla y cada uno tiene su propio id.
CREATE TABLE IF NOT EXISTS comentarios (
    id      INTEGER PRIMARY KEY AUTOINCREMENT,
    tema_id TEXT NOT NULL,
    texto   TEXT NOT NULL,
    fecha   TEXT NOT NULL
);

-- Bloques de código que guardas en cada tema.
CREATE TABLE IF NOT EXISTS codigos (
    id             INTEGER PRIMARY KEY AUTOINCREMENT,
    tema_id        TEXT NOT NULL,
    nombre_archivo TEXT NOT NULL,
    codigo         TEXT NOT NULL,
    fecha          TEXT NOT NULL
);

-- Videos y links.
CREATE TABLE IF NOT EXISTS links (
    id      INTEGER PRIMARY KEY AUTOINCREMENT,
    tema_id TEXT NOT NULL,
    titulo  TEXT NOT NULL DEFAULT '',
    url     TEXT NOT NULL,
    fecha   TEXT NOT NULL
);

-- Cada intento de quiz es UNA fila nueva (nunca se sobrescribe).
-- Así sabemos: si ya aprobaste (alguna fila con aprobado = 1),
-- cuántos intentos llevas (COUNT) y cuándo fue el último (MAX(fecha)),
-- que es lo que usa el servidor para la espera de 5 minutos.
-- Y después puedes analizar tu progreso con pandas.
CREATE TABLE IF NOT EXISTS quiz_intentos (
    id       INTEGER PRIMARY KEY AUTOINCREMENT,
    tema_id  TEXT NOT NULL,
    puntaje  INTEGER NOT NULL,
    total    INTEGER NOT NULL,
    aprobado INTEGER NOT NULL CHECK (aprobado IN (0, 1)),
    fecha    TEXT NOT NULL
);

-- El reto de cada nivel. Un nivel tiene un solo reto, por eso
-- nivel_id es PRIMARY KEY. Si retiras la entrega, la fila se borra.
CREATE TABLE IF NOT EXISTS retos (
    nivel_id  TEXT PRIMARY KEY,
    entregado INTEGER NOT NULL DEFAULT 0 CHECK (entregado IN (0, 1)),
    texto     TEXT NOT NULL DEFAULT '',
    fecha     TEXT NOT NULL
);

-- Niveles que ya abriste. Una vez se inserta la fila, el nivel queda
-- abierto para siempre (la app nunca borra filas de esta tabla).
CREATE TABLE IF NOT EXISTS niveles_desbloqueados (
    nivel_id TEXT PRIMARY KEY,
    fecha    TEXT NOT NULL
);

-- Temas que agregas tú en cualquier nivel. Nunca son obligatorios.
CREATE TABLE IF NOT EXISTS temas_propios (
    id       INTEGER PRIMARY KEY AUTOINCREMENT,
    nivel_id TEXT NOT NULL,
    nombre   TEXT NOT NULL,
    fecha    TEXT NOT NULL
);

-- Índices: son como el índice de un libro. Hacen que buscar
-- "todos los comentarios del tema X" no tenga que revisar fila por fila.
CREATE INDEX IF NOT EXISTS idx_comentarios_tema ON comentarios (tema_id);
CREATE INDEX IF NOT EXISTS idx_codigos_tema     ON codigos (tema_id);
CREATE INDEX IF NOT EXISTS idx_links_tema       ON links (tema_id);
CREATE INDEX IF NOT EXISTS idx_intentos_tema    ON quiz_intentos (tema_id, fecha);
