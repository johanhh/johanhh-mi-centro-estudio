"""
estadisticas.py: las consultas SQL de la sección "Mis estadísticas".

Las consultas están escritas a mano (sin ORM) y comentadas línea por línea.
Puedes copiarlas y probarlas en DB Browser for SQLite o con pandas:

    import sqlite3, pandas as pd
    con = sqlite3.connect("estudio.db")
    print(pd.read_sql_query(CONSULTA_PRIMER_INTENTO, con))
"""

# 1) ¿Cuántos quizzes distintos aprobaste?
CONSULTA_APROBADOS = """
SELECT COUNT(DISTINCT tema_id) AS aprobados  -- cuenta cada tema una sola vez
FROM quiz_intentos                           -- la tabla con todos tus intentos
WHERE aprobado = 1;                          -- solo los intentos que aprobaste
"""

# 2) ¿Qué porcentaje de quizzes aprobaste al primer intento?
CONSULTA_PRIMER_INTENTO = """
WITH numerados AS (                          -- CTE: una "tabla temporal" con nombre
    SELECT tema_id,
           aprobado,
           ROW_NUMBER() OVER (               -- función de ventana: numera filas...
               PARTITION BY tema_id          -- ...empezando en 1 para cada tema...
               ORDER BY fecha, id            -- ...en orden de fecha (el 1 es el primero)
           ) AS numero_intento
    FROM quiz_intentos
)
SELECT COUNT(*)                        AS quizzes_intentados,    -- temas con al menos 1 intento
       COALESCE(SUM(aprobado), 0)      AS aprobados_al_primero,  -- aprobado vale 0 o 1, así que SUM cuenta los 1
       ROUND(100.0 * SUM(aprobado) / COUNT(*), 1) AS porcentaje  -- 100.0 obliga a dividir con decimales
FROM numerados
WHERE numero_intento = 1;                    -- nos quedamos solo con el primer intento de cada tema
"""

# 3) ¿Cuántos temas dominaste cada semana?
CONSULTA_POR_SEMANA = """
SELECT date(actualizado, '-6 days', 'weekday 1') AS semana_desde,  -- el lunes de esa semana
       COUNT(*) AS temas_dominados                                 -- cuántos temas cayeron en esa semana
FROM temas_estado
WHERE estado = 'dom'                         -- solo los temas dominados
GROUP BY semana_desde                        -- un grupo por semana
ORDER BY semana_desde;                       -- de la más vieja a la más nueva
"""

# Total de intentos (para mostrar un número extra en la página).
CONSULTA_TOTAL_INTENTOS = "SELECT COUNT(*) AS total FROM quiz_intentos;"

# TODO (Johan): escribe una consulta que devuelva el tema con MÁS intentos de quiz
# y cuántos intentos tiene (pista: GROUP BY tema_id, ORDER BY ... DESC, LIMIT 1).
# Guárdala en una constante CONSULTA_TEMA_MAS_DIFICIL y agrégala al diccionario
# que devuelve calcular(), con la clave "tema_mas_dificil".
# Si nunca has hecho un quiz, la consulta no devuelve filas: piensa qué devolver en ese caso.


def calcular(con):
    """Ejecuta las consultas y devuelve un diccionario listo para enviar como JSON."""
    aprobados = con.execute(CONSULTA_APROBADOS).fetchone()["aprobados"]
    primero = con.execute(CONSULTA_PRIMER_INTENTO).fetchone()
    semanas = con.execute(CONSULTA_POR_SEMANA).fetchall()
    total = con.execute(CONSULTA_TOTAL_INTENTOS).fetchone()["total"]
    return {
        "quizzes_aprobados": aprobados,
        "total_intentos": total,
        "primer_intento": {
            "quizzes_intentados": primero["quizzes_intentados"],
            "aprobados_al_primero": primero["aprobados_al_primero"],
            "porcentaje": primero["porcentaje"],  # None si aún no hay intentos
        },
        "dominados_por_semana": [
            {"semana_desde": s["semana_desde"], "temas_dominados": s["temas_dominados"]}
            for s in semanas
        ],
        "consultas": {
            "primer_intento": CONSULTA_PRIMER_INTENTO.strip(),
            "por_semana": CONSULTA_POR_SEMANA.strip(),
        },
    }
