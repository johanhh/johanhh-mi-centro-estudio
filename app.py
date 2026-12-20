"""
app.py: el servidor Flask. Aquí viven todas las rutas /api/...

Cómo funciona, en corto:
  1. El navegador (o la ventana de pywebview) pide algo, por ejemplo
     POST /api/temas/s1-var/comentarios con {"texto": "..."}.
  2. Flask busca la función que tiene esa ruta y la ejecuta.
  3. La función revisa las reglas (reglas.py), lee o escribe en SQLite
     y devuelve una respuesta en JSON.

Para probarlo sin la ventana:  python app.py   y abre http://127.0.0.1:5000
"""
import os

from flask import Flask, g, jsonify, render_template, request

import contenido
import db
import estadisticas
import reglas


def crear_app(ruta_db=None):
    """
    "Fábrica" de la app: crea y configura Flask.
    Recibe la ruta de la base de datos para que las pruebas puedan usar
    una base de datos aparte y no tocar tu estudio.db real.
    """
    app = Flask(__name__)
    app.config["RUTA_DB"] = str(ruta_db or os.environ.get("ESTUDIO_DB") or db.RUTA_DB_PREDETERMINADA)
    app.json.ensure_ascii = False  # que las tildes salgan tal cual en el JSON
    db.inicializar(app.config["RUTA_DB"])

    # ------------------------------------------------------------ conexión
    def con():
        """Una conexión por petición: se abre la primera vez que se pide
        y se cierra sola al terminar (ver cerrar_conexion)."""
        if "con" not in g:
            g.con = db.conectar(app.config["RUTA_DB"])
        return g.con

    @app.teardown_appcontext
    def cerrar_conexion(_error):
        conexion = g.pop("con", None)
        if conexion is not None:
            conexion.close()

    # ------------------------------------------------------------ ayudas
    def error(mensaje, codigo=400, **extra):
        """Respuesta de error en JSON. El navegador muestra "mensaje" en un aviso."""
        return jsonify({"error": mensaje, **extra}), codigo

    def datos():
        """El cuerpo JSON de la petición (o {} si no mandaron nada)."""
        return request.get_json(silent=True) or {}

    def tema_abierto(tema_id):
        """Devuelve (tema, None) si el tema existe y su nivel está abierto,
        o (None, respuesta_de_error) si no."""
        tema = reglas.buscar_tema(con(), tema_id)
        if tema is None:
            return None, error("Ese tema no existe.", 404)
        if not reglas.nivel_abierto(con(), tema["nivel_id"]):
            return None, error("Ese nivel todavía está bloqueado.", 403)
        return tema, None

    # ------------------------------------------------------------ página
    @app.get("/")
    def inicio():
        return render_template("index.html")

    # ------------------------------------------------------------ estado
    @app.get("/api/estado")
    def estado():
        """Todo lo que el navegador necesita para dibujar la app."""
        c = con()

        def agrupar(sql):
            grupos = {}
            for fila in c.execute(sql):
                grupos.setdefault(fila["tema_id"], []).append(dict(fila))
            return grupos

        comentarios = agrupar("SELECT id, tema_id, texto, fecha FROM comentarios ORDER BY fecha, id")
        codigos = agrupar("SELECT id, tema_id, nombre_archivo, codigo, fecha FROM codigos ORDER BY fecha, id")
        links = agrupar("SELECT id, tema_id, titulo, url, fecha FROM links ORDER BY fecha, id")
        propios = [dict(f) for f in c.execute("SELECT id, nivel_id, nombre, fecha FROM temas_propios ORDER BY id")]

        ids = [t for n in contenido.ORDEN_NIVELES for t in contenido.temas_del_nivel(n)]
        ids += [f"p{p['id']}" for p in propios]

        temas = {}
        for tema_id in ids:
            tema = reglas.buscar_tema(c, tema_id)
            temas[tema_id] = {
                "estado": reglas.estado_efectivo(c, tema),
                "puede_dominar": reglas.puede_dominar(c, tema),
                "comentarios": comentarios.get(tema_id, []),
                "codigos": codigos.get(tema_id, []),
                "links": links.get(tema_id, []),
                "quiz": reglas.info_quiz(c, tema_id) if tema["tiene_quiz"] else None,
            }

        retos = {
            f["nivel_id"]: {"entregado": bool(f["entregado"]), "texto": f["texto"], "fecha": f["fecha"]}
            for f in c.execute("SELECT nivel_id, entregado, texto, fecha FROM retos")
        }
        abiertos = [n for n in contenido.ORDEN_NIVELES if reglas.nivel_abierto(c, n)]

        return jsonify({
            "temas": temas,
            "retos": retos,
            "desbloqueados": abiertos,
            "temas_propios": propios,
            "reglas": {"min_comentario": reglas.MIN_COMENTARIO, "min_reto": reglas.MIN_RETO},
        })

    @app.post("/api/temas/<tema_id>/estado")
    def cambiar_estado(tema_id):
        tema, falla = tema_abierto(tema_id)
        if falla:
            return falla
        nuevo = datos().get("estado")
        if nuevo not in ("pend", "est", "dom"):
            return error("Estado no válido.")
        c = con()
        if nuevo == "dom" and not reglas.puede_dominar(c, tema):
            if tema["tiene_quiz"]:
                return error("Para marcarlo como dominado tienes que aprobar el quiz.", 403)
            return error(f"Para dominarlo, responde la pregunta en tus comentarios "
                         f"(mínimo {reglas.MIN_COMENTARIO} caracteres).", 403)
        # "INSERT ... ON CONFLICT DO UPDATE" = si no existe lo crea, si existe lo actualiza.
        c.execute(
            "INSERT INTO temas_estado (tema_id, estado, actualizado) VALUES (?, ?, ?) "
            "ON CONFLICT(tema_id) DO UPDATE SET estado = excluded.estado, actualizado = excluded.actualizado",
            (tema_id, nuevo, reglas.fecha_texto()),
        )
        nuevos = reglas.revisar_desbloqueos(c)
        c.commit()
        return jsonify({"ok": True, "niveles_nuevos": nuevos})

    # ------------------------------------------------------------ comentarios
    @app.post("/api/temas/<tema_id>/comentarios")
    def crear_comentario(tema_id):
        _tema, falla = tema_abierto(tema_id)
        if falla:
            return falla
        texto = str(datos().get("texto", "")).strip()
        if not texto:
            return error("El comentario está vacío.")
        c = con()
        cur = c.execute(
            "INSERT INTO comentarios (tema_id, texto, fecha) VALUES (?, ?, ?)",
            (tema_id, texto, reglas.fecha_texto()),
        )
        c.commit()
        return jsonify({"ok": True, "id": cur.lastrowid}), 201

    @app.delete("/api/comentarios/<int:comentario_id>")
    def borrar_comentario(comentario_id):
        c = con()
        cur = c.execute("DELETE FROM comentarios WHERE id = ?", (comentario_id,))
        c.commit()
        if cur.rowcount == 0:
            return error("Ese comentario no existe.", 404)
        return jsonify({"ok": True})

    # ------------------------------------------------------------ código
    def leer_codigo():
        d = datos()
        codigo = str(d.get("codigo", "")).rstrip()
        nombre = str(d.get("nombre", "")).strip() or "codigo.py"
        return nombre[:120], codigo

    @app.post("/api/temas/<tema_id>/codigos")
    def crear_codigo(tema_id):
        _tema, falla = tema_abierto(tema_id)
        if falla:
            return falla
        nombre, codigo = leer_codigo()
        if not codigo.strip():
            return error("Escribe algo de código primero.")
        c = con()
        cur = c.execute(
            "INSERT INTO codigos (tema_id, nombre_archivo, codigo, fecha) VALUES (?, ?, ?, ?)",
            (tema_id, nombre, codigo, reglas.fecha_texto()),
        )
        c.commit()
        return jsonify({"ok": True, "id": cur.lastrowid}), 201

    @app.put("/api/codigos/<int:codigo_id>")
    def editar_codigo(codigo_id):
        nombre, codigo = leer_codigo()
        if not codigo.strip():
            return error("Escribe algo de código primero.")
        c = con()
        cur = c.execute(
            "UPDATE codigos SET nombre_archivo = ?, codigo = ?, fecha = ? WHERE id = ?",
            (nombre, codigo, reglas.fecha_texto(), codigo_id),
        )
        c.commit()
        if cur.rowcount == 0:
            return error("Ese código no existe.", 404)
        return jsonify({"ok": True})

    @app.delete("/api/codigos/<int:codigo_id>")
    def borrar_codigo(codigo_id):
        c = con()
        cur = c.execute("DELETE FROM codigos WHERE id = ?", (codigo_id,))
        c.commit()
        if cur.rowcount == 0:
            return error("Ese código no existe.", 404)
        return jsonify({"ok": True})

    # ------------------------------------------------------------ links
    @app.post("/api/temas/<tema_id>/links")
    def crear_link(tema_id):
        _tema, falla = tema_abierto(tema_id)
        if falla:
            return falla
        d = datos()
        url = str(d.get("url", "")).strip()
        if not url:
            return error("Pega un link.")
        # Siempre guardamos links seguros (https).
        if url.lower().startswith("http://"):
            url = "https://" + url[7:]
        if not url.lower().startswith("https://"):
            url = "https://" + url
        c = con()
        cur = c.execute(
            "INSERT INTO links (tema_id, titulo, url, fecha) VALUES (?, ?, ?, ?)",
            (tema_id, str(d.get("titulo", "")).strip()[:200], url, reglas.fecha_texto()),
        )
        c.commit()
        return jsonify({"ok": True, "id": cur.lastrowid}), 201

    @app.delete("/api/links/<int:link_id>")
    def borrar_link(link_id):
        c = con()
        cur = c.execute("DELETE FROM links WHERE id = ?", (link_id,))
        c.commit()
        if cur.rowcount == 0:
            return error("Ese link no existe.", 404)
        return jsonify({"ok": True})

    # ------------------------------------------------------------ quizzes
    def tema_con_quiz(tema_id):
        tema, falla = tema_abierto(tema_id)
        if falla:
            return None, falla
        if not tema["tiene_quiz"]:
            return None, error("Este tema no tiene quiz.", 404)
        return tema, None

    def puede_intentar(tema_id):
        """Regla 2: no se puede intentar si ya aprobaste o si estás en la espera de 5 minutos."""
        c = con()
        if reglas.quiz_aprobado(c, tema_id):
            return error("Ya aprobaste este quiz. Usa «Practicar otra vez».", 409)
        espera = reglas.segundos_de_espera(c, tema_id)
        if espera > 0:
            minutos = -(-espera // 60)  # división redondeando hacia arriba
            return error(f"Podrás intentarlo de nuevo en {minutos} min.", 429, espera_seg=espera)
        return None

    @app.get("/api/temas/<tema_id>/quiz")
    def pedir_quiz(tema_id):
        _tema, falla = tema_con_quiz(tema_id)
        if falla:
            return falla
        bloqueo = puede_intentar(tema_id)
        if bloqueo:
            return bloqueo
        # Regla 1: van las preguntas y las opciones, pero NO cuál es la correcta.
        return jsonify({"preguntas": reglas.preguntas_mezcladas(tema_id)})

    @app.post("/api/temas/<tema_id>/quiz")
    def responder_quiz(tema_id):
        _tema, falla = tema_con_quiz(tema_id)
        if falla:
            return falla
        bloqueo = puede_intentar(tema_id)
        if bloqueo:
            return bloqueo
        try:
            puntaje = reglas.calificar(tema_id, datos().get("respuestas"))
        except ValueError as e:
            return error(str(e))
        total = len(reglas.QUIZZES[tema_id])
        aprobado = puntaje == total  # regla 2: hay que sacar 3 de 3
        c = con()
        c.execute(
            "INSERT INTO quiz_intentos (tema_id, puntaje, total, aprobado, fecha) VALUES (?, ?, ?, ?, ?)",
            (tema_id, puntaje, total, int(aprobado), reglas.fecha_texto()),
        )
        c.commit()
        # Si fallas, solo va el puntaje: nunca cuáles preguntas fallaste.
        return jsonify({
            "puntaje": puntaje,
            "total": total,
            "aprobado": aprobado,
            "espera_seg": reglas.segundos_de_espera(c, tema_id),
        })

    @app.get("/api/temas/<tema_id>/practica")
    def pedir_practica(tema_id):
        _tema, falla = tema_con_quiz(tema_id)
        if falla:
            return falla
        if not reglas.quiz_aprobado(con(), tema_id):
            return error("La práctica se abre cuando apruebes el quiz.", 403)
        return jsonify({"preguntas": reglas.preguntas_mezcladas(tema_id)})

    @app.post("/api/temas/<tema_id>/practica")
    def responder_practica(tema_id):
        """Regla 7: después de aprobar, se puede practicar. Aquí SÍ se devuelven
        las correctas, y NO se guarda nada en quiz_intentos."""
        _tema, falla = tema_con_quiz(tema_id)
        if falla:
            return falla
        if not reglas.quiz_aprobado(con(), tema_id):
            return error("La práctica se abre cuando apruebes el quiz.", 403)
        try:
            puntaje = reglas.calificar(tema_id, datos().get("respuestas"))
        except ValueError as e:
            return error(str(e))
        correctas = {str(n): p["correcta"] for n, p in enumerate(reglas.QUIZZES[tema_id])}
        return jsonify({"puntaje": puntaje, "total": len(correctas), "correctas": correctas})

    # TODO (Johan): crea el endpoint GET /api/temas/<tema_id>/intentos que devuelva
    # la lista de intentos de quiz de ese tema (puntaje, total, aprobado y fecha),
    # del más nuevo al más viejo. Pistas:
    #   - copia la forma de otra ruta, por ejemplo @app.get("/api/estadisticas")
    #   - usa con().execute("SELECT ... FROM quiz_intentos WHERE tema_id = ? ORDER BY ...", (tema_id,))
    #   - convierte cada fila con dict(fila) y devuélvelas con jsonify(...)
    #   - pruébalo abriendo http://127.0.0.1:5000/api/temas/s1-var/intentos en el navegador

    # ------------------------------------------------------------ retos
    @app.post("/api/niveles/<nivel_id>/reto")
    def entregar_reto(nivel_id):
        if nivel_id not in contenido.ORDEN_NIVELES:
            return error("Ese nivel no existe.", 404)
        c = con()
        if not reglas.nivel_abierto(c, nivel_id):
            return error("Ese nivel todavía está bloqueado.", 403)
        faltan = reglas.obligatorios_que_faltan(c, nivel_id)
        if faltan:  # regla 5
            return error(f"Primero domina todos los temas obligatorios. Te faltan {len(faltan)}.", 403)
        texto = str(datos().get("texto", "")).strip()
        if len(texto) < reglas.MIN_RETO:
            return error(f"Tu entrega necesita al menos {reglas.MIN_RETO} caracteres.")
        c.execute(
            "INSERT INTO retos (nivel_id, entregado, texto, fecha) VALUES (?, 1, ?, ?) "
            "ON CONFLICT(nivel_id) DO UPDATE SET entregado = 1, texto = excluded.texto, fecha = excluded.fecha",
            (nivel_id, texto, reglas.fecha_texto()),
        )
        nuevos = reglas.revisar_desbloqueos(c)
        c.commit()
        return jsonify({"ok": True, "niveles_nuevos": nuevos})

    @app.delete("/api/niveles/<nivel_id>/reto")
    def retirar_reto(nivel_id):
        c = con()
        c.execute("DELETE FROM retos WHERE nivel_id = ?", (nivel_id,))
        c.commit()
        return jsonify({"ok": True})

    # ------------------------------------------------------------ temas propios
    @app.post("/api/temas-propios")
    def crear_tema_propio():
        d = datos()
        nivel_id = d.get("nivel_id")
        nombre = str(d.get("nombre", "")).strip()[:80]
        if nivel_id not in contenido.ORDEN_NIVELES:
            return error("Ese nivel no existe.", 404)
        if not nombre:
            return error("Ponle un nombre al tema.")
        c = con()
        if not reglas.nivel_abierto(c, nivel_id):
            return error("Ese nivel todavía está bloqueado.", 403)
        cur = c.execute(
            "INSERT INTO temas_propios (nivel_id, nombre, fecha) VALUES (?, ?, ?)",
            (nivel_id, nombre, reglas.fecha_texto()),
        )
        c.commit()
        return jsonify({"ok": True, "id": f"p{cur.lastrowid}"}), 201

    @app.delete("/api/temas-propios/<int:propio_id>")
    def borrar_tema_propio(propio_id):
        c = con()
        tema_id = f"p{propio_id}"
        cur = c.execute("DELETE FROM temas_propios WHERE id = ?", (propio_id,))
        if cur.rowcount == 0:
            return error("Ese tema no existe.", 404)
        # Borramos también todo lo que guardaste dentro de ese tema.
        for tabla in ("temas_estado", "comentarios", "codigos", "links"):
            c.execute(f"DELETE FROM {tabla} WHERE tema_id = ?", (tema_id,))
        c.commit()
        return jsonify({"ok": True})

    # ------------------------------------------------------------ estadísticas
    @app.get("/api/estadisticas")
    def ver_estadisticas():
        return jsonify(estadisticas.calcular(con()))

    return app


if __name__ == "__main__":
    # Modo navegador, útil para programar: python app.py
    crear_app().run(host="127.0.0.1", port=5000, debug=True)
