"""
Pruebas automáticas de la API. Usan una base de datos TEMPORAL,
así que nunca tocan tu estudio.db.

Correr todas:   python -m unittest -v
"""
import json
import re
import sys
import tempfile
import unittest
from datetime import timedelta
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

import contenido  # noqa: E402
import db  # noqa: E402
import reglas  # noqa: E402
from app import crear_app  # noqa: E402
from quizzes import QUIZZES  # noqa: E402

RAIZ = Path(__file__).resolve().parents[1]


class PruebasAPI(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.app = crear_app(Path(self.tmp.name) / "prueba.db")
        self.c = self.app.test_client()
        self.ahora_real = reglas.ahora
        self.desfase = timedelta(0)
        # "Reloj" que podemos adelantar para no esperar 5 minutos de verdad.
        reglas.ahora = lambda: self.ahora_real() + self.desfase

    def tearDown(self):
        reglas.ahora = self.ahora_real
        self.tmp.cleanup()

    # ---------------- ayudas
    def estado(self):
        return self.c.get("/api/estado").get_json()

    def responder(self, tema_id, bien=True):
        r = self.c.get(f"/api/temas/{tema_id}/quiz")
        self.assertEqual(r.status_code, 200, r.get_json())
        preguntas = r.get_json()["preguntas"]
        respuestas = []
        for p in preguntas:
            correcta = QUIZZES[tema_id][p["n"]]["correcta"]
            opcion = correcta if bien else next(o for o in p["opciones"] if o != correcta)
            respuestas.append({"n": p["n"], "opcion": opcion})
        return self.c.post(f"/api/temas/{tema_id}/quiz", json={"respuestas": respuestas})

    # ---------------- pruebas
    def test_crear_y_borrar_comentario(self):
        r = self.c.post("/api/temas/s1-var/comentarios", json={"texto": "Una variable es una caja"})
        self.assertEqual(r.status_code, 201)
        cid = r.get_json()["id"]
        self.assertEqual(self.estado()["temas"]["s1-var"]["comentarios"][0]["texto"], "Una variable es una caja")
        self.assertEqual(self.c.delete(f"/api/comentarios/{cid}").status_code, 200)
        self.assertEqual(self.estado()["temas"]["s1-var"]["comentarios"], [])

    def test_guardar_y_editar_codigo(self):
        r = self.c.post("/api/temas/s1-fn/codigos", json={"nombre": "doble.py", "codigo": "def doble(n):\n    return n * 2"})
        kid = r.get_json()["id"]
        self.c.put(f"/api/codigos/{kid}", json={"nombre": "doble.py", "codigo": "print(2)"})
        codigos = self.estado()["temas"]["s1-fn"]["codigos"]
        self.assertEqual(codigos[0]["codigo"], "print(2)")
        self.assertEqual(self.c.delete(f"/api/codigos/{kid}").status_code, 200)

    def test_link_se_guarda_con_https(self):
        self.c.post("/api/temas/s1-var/links", json={"titulo": "Video", "url": "http://youtu.be/abc"})
        self.assertEqual(self.estado()["temas"]["s1-var"]["links"][0]["url"], "https://youtu.be/abc")

    def test_el_navegador_no_recibe_respuestas(self):
        datos = self.c.get("/api/temas/s1-var/quiz").get_json()
        self.assertNotIn("correcta", json.dumps(datos))
        self.assertEqual(len(datos["preguntas"]), 3)

    def test_fallar_quiz_bloquea_5_minutos(self):
        r = self.responder("s1-var", bien=False).get_json()
        self.assertEqual(r["puntaje"], 0)
        self.assertFalse(r["aprobado"])
        self.assertEqual(set(r), {"puntaje", "total", "aprobado", "espera_seg"})  # no dice cuáles fallaste
        self.assertGreater(r["espera_seg"], 290)
        # Intentar otra vez enseguida: el servidor lo rechaza.
        self.assertEqual(self.c.get("/api/temas/s1-var/quiz").status_code, 429)
        self.assertEqual(self.c.post("/api/temas/s1-var/quiz", json={"respuestas": []}).status_code, 429)
        # 4 minutos después, sigue bloqueado; a los 5 minutos y 1 segundo, ya no.
        self.desfase = timedelta(minutes=4)
        self.assertEqual(self.c.get("/api/temas/s1-var/quiz").status_code, 429)
        self.desfase = timedelta(minutes=5, seconds=1)
        self.assertEqual(self.c.get("/api/temas/s1-var/quiz").status_code, 200)

    def test_no_se_puede_dominar_sin_aprobar(self):
        r = self.c.post("/api/temas/s1-var/estado", json={"estado": "dom"})
        self.assertEqual(r.status_code, 403)
        self.assertEqual(self.responder("s1-var").get_json()["aprobado"], True)
        self.assertEqual(self.c.post("/api/temas/s1-var/estado", json={"estado": "dom"}).status_code, 200)
        # Después de aprobar: no más intentos, pero sí práctica (que no cuenta).
        self.assertEqual(self.c.get("/api/temas/s1-var/quiz").status_code, 409)
        p = self.c.get("/api/temas/s1-var/practica").get_json()["preguntas"]
        r = self.c.post("/api/temas/s1-var/practica", json={"respuestas": [{"n": q["n"], "opcion": q["opciones"][0]} for q in p]})
        self.assertIn("correctas", r.get_json())
        self.assertEqual(self.estado()["temas"]["s1-var"]["quiz"]["intentos"], 1)

    def test_practica_cerrada_antes_de_aprobar(self):
        self.assertEqual(self.c.get("/api/temas/s1-var/practica").status_code, 403)

    def test_nivel_bloqueado_rechaza_cambios(self):
        self.assertEqual(self.c.post("/api/temas/s7-fstr/comentarios", json={"texto": "hola"}).status_code, 403)
        self.assertEqual(self.c.get("/api/temas/s7-fstr/quiz").status_code, 403)

    def test_reto_y_desbloqueo_del_nivel_2(self):
        # El reto no se puede entregar mientras falten temas.
        r = self.c.post("/api/niveles/s1/reto", json={"texto": "x" * 100})
        self.assertEqual(r.status_code, 403)
        for tema_id in contenido.temas_obligatorios("s1"):
            self.assertTrue(self.responder(tema_id).get_json()["aprobado"])
            self.assertEqual(self.c.post(f"/api/temas/{tema_id}/estado", json={"estado": "dom"}).status_code, 200)
        self.assertNotIn("s7", self.estado()["desbloqueados"])
        # Entrega muy corta: rechazada.
        self.assertEqual(self.c.post("/api/niveles/s1/reto", json={"texto": "corto"}).status_code, 400)
        r = self.c.post("/api/niveles/s1/reto", json={"texto": "def mayor(l):\n    m = l[0]\n    for n in l:\n        if n > m:\n            m = n\n    return m  # sin usar max()"})
        self.assertEqual(r.status_code, 200)
        self.assertEqual(r.get_json()["niveles_nuevos"][0]["numero"], 2)
        self.assertIn("s7", self.estado()["desbloqueados"])
        # Si retiro la entrega, el Nivel 2 sigue abierto para siempre.
        self.c.delete("/api/niveles/s1/reto")
        self.assertIn("s7", self.estado()["desbloqueados"])

    def test_tema_sin_quiz_pide_comentario_de_60(self):
        # Abrimos el nivel 10 a mano para probar un tema del proyecto de portafolio.
        con = db.conectar(self.app.config["RUTA_DB"])
        con.execute("INSERT INTO niveles_desbloqueados VALUES ('s6', '2026-01-01T00:00:00')")
        con.commit(); con.close()
        self.assertEqual(self.c.post("/api/temas/s6-pick/estado", json={"estado": "dom"}).status_code, 403)
        self.c.post("/api/temas/s6-pick/comentarios", json={"texto": "muy corto"})
        self.assertEqual(self.c.post("/api/temas/s6-pick/estado", json={"estado": "dom"}).status_code, 403)
        self.c.post("/api/temas/s6-pick/comentarios", json={"texto": "Me interesan el fútbol colombiano, los precios del mercado y la música."})
        self.assertEqual(self.c.post("/api/temas/s6-pick/estado", json={"estado": "dom"}).status_code, 200)

    def test_temas_propios(self):
        tid = self.c.post("/api/temas-propios", json={"nivel_id": "s1", "nombre": "Recursión"}).get_json()["id"]
        self.c.post(f"/api/temas/{tid}/comentarios", json={"texto": "nota"})
        self.assertEqual(self.c.post(f"/api/temas/{tid}/estado", json={"estado": "dom"}).status_code, 200)
        self.assertEqual(self.c.delete(f"/api/temas-propios/{tid[1:]}").status_code, 200)
        self.assertNotIn(tid, self.estado()["temas"])

    def test_estadisticas(self):
        self.responder("s1-var", bien=False)
        self.desfase = timedelta(minutes=6)
        self.responder("s1-var")
        self.responder("s1-if")
        self.c.post("/api/temas/s1-if/estado", json={"estado": "dom"})
        e = self.c.get("/api/estadisticas").get_json()
        self.assertEqual(e["quizzes_aprobados"], 2)
        self.assertEqual(e["total_intentos"], 3)
        self.assertEqual(e["primer_intento"]["aprobados_al_primero"], 1)
        self.assertEqual(e["primer_intento"]["porcentaje"], 50.0)
        self.assertEqual(e["dominados_por_semana"][0]["temas_dominados"], 1)

    def test_contenido_js_coincide_con_contenido_py(self):
        """Los temas del navegador y los del servidor deben ser los mismos."""
        js = (RAIZ / "static" / "js" / "contenido.js").read_text(encoding="utf-8")
        claves_js = set(re.findall(r"\{k:'([a-z]+)'", js))
        claves_py = {k for temas in contenido.TEMAS_POR_NIVEL.values() for k in temas}
        self.assertEqual(claves_js, claves_py)
        self.assertTrue(set(QUIZZES) <= {t for n in contenido.ORDEN_NIVELES for t in contenido.temas_del_nivel(n)})


if __name__ == "__main__":
    unittest.main()
