"""
reglas.py: las reglas del juego, aplicadas en el SERVIDOR.

¿Por qué aquí y no en el navegador? Porque cualquier cosa que viva en el
navegador se puede cambiar con las herramientas de desarrollador (F12).
El navegador solo muestra; el que decide si algo se puede hacer es Python.

Todas las funciones reciben "con", la conexión abierta a la base de datos.
"""
import random
from datetime import datetime, timedelta

import contenido
from quizzes import QUIZZES

ESPERA_QUIZ = timedelta(minutes=5)  # tiempo de espera después de fallar un quiz
MIN_COMENTARIO = 60                 # caracteres para dominar un tema sin quiz
MIN_RETO = 80                       # caracteres mínimos de la entrega de un reto


# ---------------------------------------------------------------- fechas
def ahora():
    """La hora actual. Está en una función aparte para que las pruebas
    puedan "adelantar el reloj" sin esperar 5 minutos de verdad."""
    return datetime.now()


def fecha_texto(dt=None):
    """Convierte una fecha a texto ISO, que es como la guardamos en SQLite."""
    return (dt or ahora()).isoformat(timespec="seconds")


# ---------------------------------------------------------------- temas
def buscar_tema(con, tema_id):
    """
    Devuelve un diccionario con la información de un tema, o None si no existe.
    Sirve para los temas del curso ('s1-var') y para los propios ('p3').
    """
    nivel_id = contenido.nivel_de_tema_del_curso(tema_id)
    if nivel_id:
        return {
            "id": tema_id,
            "nivel_id": nivel_id,
            "propio": False,
            "opcional": tema_id in contenido.OPCIONALES,
            "tiene_quiz": tema_id in QUIZZES,
        }
    # ¿Es un tema propio? Su id es "p" + un número.
    if tema_id.startswith("p") and tema_id[1:].isdigit():
        fila = con.execute(
            "SELECT nivel_id FROM temas_propios WHERE id = ?", (int(tema_id[1:]),)
        ).fetchone()
        if fila:
            return {"id": tema_id, "nivel_id": fila["nivel_id"], "propio": True,
                    "opcional": True, "tiene_quiz": False}
    return None


def nivel_abierto(con, nivel_id):
    """El Nivel 1 siempre está abierto; los demás, si tienen fila en niveles_desbloqueados."""
    if nivel_id == contenido.ORDEN_NIVELES[0]:
        return True
    fila = con.execute(
        "SELECT 1 FROM niveles_desbloqueados WHERE nivel_id = ?", (nivel_id,)
    ).fetchone()
    return fila is not None


# ---------------------------------------------------------------- quizzes
def quiz_aprobado(con, tema_id):
    fila = con.execute(
        "SELECT 1 FROM quiz_intentos WHERE tema_id = ? AND aprobado = 1 LIMIT 1", (tema_id,)
    ).fetchone()
    return fila is not None


def segundos_de_espera(con, tema_id):
    """
    Cuántos segundos faltan para poder intentar el quiz otra vez.
    0 = puedes intentarlo ya. Se calcula con la fecha del ÚLTIMO intento.
    """
    fila = con.execute(
        "SELECT aprobado, fecha FROM quiz_intentos WHERE tema_id = ? "
        "ORDER BY fecha DESC, id DESC LIMIT 1",
        (tema_id,),
    ).fetchone()
    if fila is None or fila["aprobado"] == 1:
        return 0
    desbloqueo = datetime.fromisoformat(fila["fecha"]) + ESPERA_QUIZ
    faltan = (desbloqueo - ahora()).total_seconds()
    return max(0, int(faltan + 0.999))  # redondeamos hacia arriba


def info_quiz(con, tema_id):
    """Resumen del quiz de un tema para el navegador (sin respuestas, claro)."""
    intentos = con.execute(
        "SELECT puntaje, total, aprobado, fecha FROM quiz_intentos "
        "WHERE tema_id = ? ORDER BY fecha, id",
        (tema_id,),
    ).fetchall()
    info = {
        "intentos": len(intentos),
        "aprobado": False,
        "aprobado_en": None,
        "intento_aprobado": None,
        "ultimo_puntaje": intentos[-1]["puntaje"] if intentos else None,
        "total": len(QUIZZES[tema_id]),
        "espera_seg": segundos_de_espera(con, tema_id),
    }
    for numero, intento in enumerate(intentos, start=1):
        if intento["aprobado"]:
            info.update(aprobado=True, aprobado_en=intento["fecha"], intento_aprobado=numero)
            break
    return info


def preguntas_mezcladas(tema_id, con_respuestas=False):
    """
    Prepara las preguntas para enviarlas al navegador.
    Se mezcla el orden de las preguntas y de las opciones en cada intento.
    "n" es el número original de la pregunta, para saber cuál es cuando vuelva.
    Solo en modo práctica (con_respuestas=True) se incluye la correcta.
    """
    preguntas = []
    for n, p in enumerate(QUIZZES[tema_id]):
        opciones = [p["correcta"]] + p["distractores"]
        random.shuffle(opciones)
        item = {"n": n, "pregunta": p["pregunta"], "opciones": opciones}
        if con_respuestas:
            item["correcta"] = p["correcta"]
        preguntas.append(item)
    random.shuffle(preguntas)
    return preguntas


def calificar(tema_id, respuestas):
    """
    respuestas = [{"n": 0, "opcion": "texto elegido"}, ...]
    Devuelve el puntaje, o lanza ValueError si las respuestas no son válidas.
    """
    banco = QUIZZES[tema_id]
    if not isinstance(respuestas, list) or len(respuestas) != len(banco):
        raise ValueError("Responde todas las preguntas.")
    vistas = set()
    puntaje = 0
    for r in respuestas:
        n = r.get("n") if isinstance(r, dict) else None
        if not isinstance(n, int) or not 0 <= n < len(banco) or n in vistas:
            raise ValueError("Las respuestas no tienen el formato correcto.")
        vistas.add(n)
        if r.get("opcion") == banco[n]["correcta"]:
            puntaje += 1
    return puntaje


# ---------------------------------------------------------------- dominar
def comentario_suficiente(con, tema_id):
    """¿Hay al menos un comentario de 60 caracteres o más (sin contar espacios de los bordes)?"""
    for fila in con.execute("SELECT texto FROM comentarios WHERE tema_id = ?", (tema_id,)):
        if len(fila["texto"].strip()) >= MIN_COMENTARIO:
            return True
    return False


def puede_dominar(con, tema):
    """
    Regla 4: un tema solo se puede marcar como dominado si...
      - es propio u opcional: siempre;
      - tiene quiz: si lo aprobaste;
      - no tiene quiz (portafolio): si escribiste un comentario de 60+ caracteres.
    """
    if tema["propio"] or tema["opcional"]:
        return True
    if tema["tiene_quiz"]:
        return quiz_aprobado(con, tema["id"])
    return comentario_suficiente(con, tema["id"])


def estado_guardado(con, tema_id):
    fila = con.execute("SELECT estado FROM temas_estado WHERE tema_id = ?", (tema_id,)).fetchone()
    return fila["estado"] if fila else "pend"


def estado_efectivo(con, tema):
    """
    El estado que de verdad cuenta. Si estaba "dominado" pero ya no cumple
    la regla (por ejemplo, borraste el comentario que lo justificaba),
    cuenta como "estudiando".
    """
    estado = estado_guardado(con, tema["id"])
    if estado == "dom" and not puede_dominar(con, tema):
        return "est"
    return estado


# ---------------------------------------------------------------- niveles y retos
def obligatorios_que_faltan(con, nivel_id):
    """Lista de temas obligatorios del nivel que todavía no están dominados."""
    faltan = []
    for tema_id in contenido.temas_obligatorios(nivel_id):
        if estado_efectivo(con, buscar_tema(con, tema_id)) != "dom":
            faltan.append(tema_id)
    return faltan


def reto_entregado(con, nivel_id):
    fila = con.execute(
        "SELECT entregado FROM retos WHERE nivel_id = ?", (nivel_id,)
    ).fetchone()
    return bool(fila and fila["entregado"])


def nivel_completo(con, nivel_id):
    """Regla 6: todos los obligatorios dominados + reto entregado."""
    return not obligatorios_que_faltan(con, nivel_id) and reto_entregado(con, nivel_id)


def revisar_desbloqueos(con):
    """
    Recorre los niveles en orden y abre el siguiente si el anterior está completo.
    Devuelve la lista de niveles que se acaban de abrir (para mostrar un aviso).
    Nunca cierra un nivel: una vez abierto, queda abierto para siempre.
    """
    nuevos = []
    orden = contenido.ORDEN_NIVELES
    for i in range(1, len(orden)):
        nivel_id, anterior = orden[i], orden[i - 1]
        if nivel_abierto(con, nivel_id):
            continue
        if nivel_abierto(con, anterior) and nivel_completo(con, anterior):
            con.execute(
                "INSERT INTO niveles_desbloqueados (nivel_id, fecha) VALUES (?, ?)",
                (nivel_id, fecha_texto()),
            )
            nuevos.append({
                "id": nivel_id,
                "numero": contenido.numero_de_nivel(nivel_id),
                "nombre": contenido.NOMBRES_NIVELES[nivel_id],
            })
    return nuevos
