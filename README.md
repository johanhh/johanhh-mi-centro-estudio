<p align="center"><img src="static/logo.png" width="160" alt="Logo de Mi centro de estudio"></p>

# Mi centro de estudio

App de escritorio para aprender programación y análisis de datos por niveles: Python, archivos, SQL, pandas, visualización, estadística y un proyecto de portafolio.

Tiene 11 niveles. Cada tema trae una explicación, un ejemplo de código y una pregunta para pensar. Además puedes guardar tus comentarios, tu código y tus links. Para dominar un tema tienes que aprobar su quiz (3 de 3), y para abrir el siguiente nivel tienes que dominar los temas obligatorios y entregar el reto.

Todo se guarda en tu computador, en una base de datos **SQLite** (`estudio.db`).

**Tecnologías:** Python · Flask · SQLite (SQL escrito a mano, sin ORM) · HTML/CSS/JavaScript · highlight.js · pywebview

---

## Instalación (Windows, paso a paso)

Necesitas **Python 3.10 o más nuevo**. Abre una terminal (PowerShell) en la carpeta del proyecto y escribe:

```powershell
python -m venv .venv
```
Crea el entorno virtual: una carpeta `.venv` con las librerías solo de este proyecto.

```powershell
.venv\Scripts\activate
```
Lo activa. Vas a ver `(.venv)` al inicio de la línea.

> Si PowerShell no te deja activarlo por "ejecución de scripts deshabilitada", corre una vez
> `Set-ExecutionPolicy -Scope CurrentUser RemoteSigned` y vuelve a intentarlo.

```powershell
pip install -r requirements.txt
```
Instala Flask y pywebview.

## Cómo abrirla

- **Con doble clic:** abre `iniciar.bat`. Se abre la ventana de la app.
- **Desde la terminal** (útil si algo falla, porque ves los errores): `python escritorio.py`
- **En el navegador** (útil mientras programas): `python app.py` y abre http://127.0.0.1:5000

La primera vez se crea `estudio.db` sola.

Si la app no abre con doble clic, revisa el archivo `error.log` que aparece en la carpeta.

### Accesos directos: menú Inicio, barra de tareas y arranque automático

Corre esto una vez, desde la carpeta del proyecto (y otra vez si mueves la carpeta):

```powershell
powershell -ExecutionPolicy Bypass -File .\crear_accesos.ps1
```

Eso crea dos accesos directos con el logo:

- **En el menú Inicio.** Para tenerla en la barra de tareas: abre Inicio, busca «Mi centro de estudio», clic derecho → **Anclar a la barra de tareas**.
- **En la carpeta Inicio de Windows.** Cada vez que prendas el PC, la app se abre **minimizada** en la barra de tareas.

Los dos usan el mismo «ID de app» que `escritorio.py`. Por eso el ícono anclado y la ventana abierta se ven como un solo botón en la barra.

Para que no se abra sola al prender el PC: `Win + R`, escribe `shell:startup` y borra «Mi centro de estudio».

---

## Estructura de carpetas

```
mi-centro-estudio/
├── app.py              ← servidor Flask: todas las rutas /api/...
├── reglas.py           ← reglas anti-trampa (quizzes, dominar, retos, desbloqueo)
├── db.py               ← abre estudio.db y crea las tablas con schema.sql
├── schema.sql          ← los CREATE TABLE
├── contenido.py        ← niveles y temas (lo que el servidor necesita saber)
├── quizzes.py          ← preguntas CON respuestas (solo las ve el servidor)
├── estadisticas.py     ← consultas SQL de "Mis estadísticas"
├── escritorio.py       ← abre la ventana de escritorio con pywebview
├── iniciar.bat         ← doble clic para abrir la app
├── crear_accesos.ps1   ← accesos directos (menú Inicio y arranque automático)
├── requirements.txt    ← librerías que hay que instalar
├── templates/
│   └── index.html      ← la página (Flask la entrega)
├── static/
│   ├── css/styles.css  ← todo el diseño
│   ├── js/contenido.js ← niveles, explicaciones y ejemplos (SIN respuestas)
│   ├── js/app.js       ← la lógica de la interfaz (habla con la API con fetch)
│   ├── fonts/          ← Fredoka, Nunito y JetBrains Mono (sin internet)
│   ├── vendor/         ← highlight.js (colores del código)
│   ├── logo.svg        ← el logo (dibujo original)
│   ├── logo.png
│   └── icono.ico       ← el logo en todos los tamaños que usa Windows
├── tests/test_app.py   ← pruebas automáticas
└── estudio.db          ← tus datos (se crea sola y NO se sube a Git)
```

## La base de datos

| Tabla | Qué guarda |
|---|---|
| `temas_estado` | El estado de cada tema: `pend`, `est` o `dom`. Si un tema no tiene fila, está pendiente. |
| `comentarios` | Tus comentarios (muchos por tema). |
| `codigos` | Tu código guardado (muchos por tema). |
| `links` | Tus videos y links (muchos por tema). |
| `quiz_intentos` | **Cada** intento de quiz: puntaje, total, si aprobaste y la fecha. |
| `retos` | La entrega del reto de cada nivel. |
| `niveles_desbloqueados` | Los niveles que ya abriste (quedan abiertos para siempre). |
| `temas_propios` | Los temas que agregas tú. |

Los temas del curso tienen ids como `s1-var`. Los temas propios tienen ids como `p3`.

Para analizar tus intentos con pandas:

```python
import sqlite3
import pandas as pd

con = sqlite3.connect("estudio.db")
intentos = pd.read_sql_query("SELECT * FROM quiz_intentos", con, parse_dates=["fecha"])
print(intentos.groupby("tema_id")["puntaje"].mean())
```

## Reglas anti-trampa (viven en el servidor)

1. Las respuestas correctas están solo en `quizzes.py`. El navegador recibe las preguntas sin saber cuál es la correcta.
2. Se aprueba con 3 de 3. Si fallas, solo ves tu puntaje y esperas 5 minutos para el siguiente intento.
3. Las preguntas y las opciones se mezclan en cada intento.
4. Un tema solo se puede marcar como "Dominado" si aprobaste su quiz. Los temas sin quiz piden un comentario tuyo de 60 caracteres o más.
5. El reto se entrega cuando dominas todos los temas obligatorios del nivel, y la entrega necesita 80 caracteres o más.
6. El siguiente nivel se abre cuando completas el anterior, y queda abierto para siempre.
7. Después de aprobar puedes "Practicar otra vez": ahí sí ves las respuestas, pero no cuenta como intento.

## Pruebas

```powershell
python -m unittest discover -s tests -v
```

Las pruebas usan una base de datos temporal y nunca tocan tu `estudio.db`.

## Tareas para practicar

Busca `TODO (Johan):` en el código. Son 3 tareas pequeñas:

1. `estadisticas.py`: una consulta SQL para el tema con más intentos.
2. `app.py`: un endpoint `GET /api/temas/<id>/intentos`.
3. `static/js/app.js`: un botón para cerrar todos los temas abiertos.
