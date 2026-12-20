"""
contenido.py: lo que el SERVIDOR necesita saber de la ruta de estudio.

Las explicaciones, los ejemplos y los colores están en static/js/contenido.js
(eso lo usa el navegador para dibujar). Aquí solo está lo necesario para
aplicar las reglas: el orden de los niveles, qué temas tiene cada uno y
cuáles son opcionales.

Si agregas un tema nuevo al curso, agrégalo en los DOS archivos con la
misma clave (las pruebas en tests/ revisan que coincidan).
"""

# Orden de los niveles: el primero es el Nivel 1, el segundo el Nivel 2, etc.
ORDEN_NIVELES = ["s1", "s7", "s2", "s3", "s8", "s4", "s5", "s9", "s10", "s6", "s11"]

NOMBRES_NIVELES = {
    "s1": "Fundamentos de Python",
    "s7": "Python intermedio",
    "s2": "Archivos y herramientas",
    "s3": "SQL básico",
    "s8": "SQL intermedio",
    "s4": "Pandas",
    "s5": "Visualización",
    "s9": "Estadística para datos",
    "s10": "Herramientas del analista",
    "s6": "Proyecto de portafolio",
    "s11": "Machine learning y nube",
}

# Las claves de los temas de cada nivel. El id completo del tema es
# "nivel-clave", por ejemplo "s1" + "var" -> "s1-var".
TEMAS_POR_NIVEL = {
    "s1": ["var", "if", "loop", "fn", "list", "dict", "err"],
    "s7": ["fstr", "comp", "mod", "date", "poo", "lam"],
    "s2": ["term", "txt", "csv", "json", "pip", "git", "jup"],
    "s3": ["sel", "ord", "grp", "join", "crt"],
    "s8": ["case", "having", "sub", "cte", "win", "pg"],
    "s4": ["np", "df", "read", "filt", "clean", "agg", "merge", "fechas"],
    "s5": ["mpl", "charts", "sns", "bi", "story"],
    "s9": ["cent", "disp", "dist", "corr", "ab"],
    "s10": ["excel", "pbi", "api", "scrap", "auto"],
    "s6": ["pick", "an", "gh", "port"],
    "s11": ["ml", "reg", "clus", "etl", "bq"],
}

# Temas opcionales: no hace falta dominarlos para pasar de nivel.
OPCIONALES = {"s7-lam", "s5-sns", "s9-ab", "s10-scrap", "s10-auto", "s11-clus", "s11-bq"}


def temas_del_nivel(nivel_id):
    """Lista de ids completos de los temas del curso en un nivel."""
    return [f"{nivel_id}-{clave}" for clave in TEMAS_POR_NIVEL[nivel_id]]


def temas_obligatorios(nivel_id):
    """Los temas que SÍ hay que dominar para completar el nivel."""
    return [t for t in temas_del_nivel(nivel_id) if t not in OPCIONALES]


def nivel_de_tema_del_curso(tema_id):
    """Devuelve el nivel de un tema del curso, o None si no existe."""
    for nivel_id in ORDEN_NIVELES:
        if tema_id in temas_del_nivel(nivel_id):
            return nivel_id
    return None


def numero_de_nivel(nivel_id):
    """'s1' -> 1, 's7' -> 2, ... (el número que ves en la app)."""
    return ORDEN_NIVELES.index(nivel_id) + 1
