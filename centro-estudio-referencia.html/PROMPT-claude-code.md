# Prompt para Claude Code: Mi centro de estudio

> Copia todo lo que está debajo de la línea y pégalo en Claude Code. Antes, pon el archivo `centro-estudio-referencia.html` dentro de la carpeta del proyecto.

---

Hola. Quiero construir una app de escritorio local llamada **"Mi centro de estudio"** para aprender programación y análisis de datos por niveles. En esta carpeta está `centro-estudio-referencia.html`, un prototipo que ya funciona: **léelo completo antes de empezar**. Tiene el diseño, todo el contenido (11 niveles, temas, explicaciones, ejemplos de código y el banco de quizzes en la constante `QZ`) y la lógica de niveles, quizzes y retos. El prototipo guarda los datos con `claude.use("db")`, que solo existe en Claude. Tu trabajo es **convertirlo en un proyecto real con su propia base de datos en mi computador**.

## Sobre mí (importante)

- Estoy aprendiendo. Mi primer lenguaje es Python y quiero llegar a ser analista de datos.
- **No quiero que la IA haga todo por mí.** Mientras construyes, explícame en español y con palabras sencillas qué hace cada archivo y cada parte importante, como si me enseñaras.
- Cuando termines, déjame **3 tareas pequeñas marcadas con `# TODO (Johan):`** para que yo las programe solo (por ejemplo: un endpoint simple o un botón nuevo). No las resuelvas.
- Uso Windows.

## Tecnologías

- **Backend:** Python + **Flask**.
- **Base de datos:** **SQLite** (un archivo `estudio.db` en la carpeta del proyecto), usando el módulo `sqlite3` de Python con SQL escrito a mano, **sin ORM**, porque quiero aprender SQL.
- **Frontend:** el HTML, CSS y JS del prototipo, separado en archivos (`templates/index.html`, `static/css/styles.css`, `static/js/app.js`, `static/js/contenido.js` con los niveles y los quizzes).
- **Resaltado de código:** highlight.js. Descárgalo dentro de `static/vendor/` para que funcione sin internet.
- **Ventana de escritorio:** **pywebview**, para que se abra como una app con su propia ventana y no como una pestaña del navegador.

## Estructura de la base de datos (SQLite)

Diseña las tablas y explícame por qué las diseñaste así. Como mínimo:

- `temas_estado`: id del tema, estado (`pend` / `est` / `dom`), fecha de actualización.
- `comentarios`: id, id del tema, texto, fecha.
- `codigos`: id, id del tema, nombre del archivo, código, fecha.
- `links`: id, id del tema, título, url, fecha.
- `quiz_intentos`: id, id del tema, puntaje, total, aprobado (0/1), fecha. **Guarda cada intento**, no solo el último, para poder analizar mi progreso después con pandas.
- `retos`: id del nivel, entregado (0/1), texto de la entrega, fecha.
- `niveles_desbloqueados`: id del nivel, fecha de desbloqueo.
- `temas_propios`: id, id del nivel, nombre, fecha.

Crea un archivo `schema.sql` con los `CREATE TABLE` y haz que la app cree la base de datos automáticamente la primera vez que se abre.

## API (Flask)

Endpoints REST que reemplacen el `claude.use("db")` del prototipo. Por ejemplo:

- `GET /api/estado`: todo lo que el frontend necesita al cargar.
- `POST /api/temas/<id>/estado`
- `POST /api/temas/<id>/comentarios` y `DELETE /api/comentarios/<id>`
- `POST /api/temas/<id>/codigos`, `PUT /api/codigos/<id>` y `DELETE /api/codigos/<id>`
- `POST /api/temas/<id>/links` y `DELETE /api/links/<id>`
- `POST /api/temas/<id>/quiz`: recibe las respuestas y **el servidor calcula el puntaje**.
- `POST /api/niveles/<id>/reto` y `DELETE /api/niveles/<id>/reto`
- `POST /api/temas-propios` y `DELETE /api/temas-propios/<id>`

## Reglas anti-trampa (deben vivir en el servidor, no solo en el navegador)

1. **Las respuestas correctas de los quizzes deben quedar solo en el backend** (por ejemplo, en `quizzes.py` o en una tabla). El navegador recibe las preguntas y las opciones **sin saber cuál es la correcta**.
2. Para aprobar se necesita **3 de 3**. Si fallo, el servidor responde solo con el puntaje, **sin decir cuáles fallé**, y bloquea un nuevo intento por **5 minutos** (validado en el servidor con la fecha del último intento).
3. Las preguntas y las opciones se mezclan en cada intento.
4. **No se puede marcar un tema como "Dominado"** si no aprobé su quiz. Los temas sin quiz (los del proyecto de portafolio) exigen un comentario mío de al menos 60 caracteres. El servidor debe rechazar el cambio si no se cumple.
5. El **reto** de un nivel solo se puede entregar cuando todos los temas obligatorios del nivel están dominados, y la entrega necesita al menos 80 caracteres.
6. Un nivel se desbloquea cuando el anterior tiene todos sus temas obligatorios dominados y el reto entregado. Una vez desbloqueado, queda abierto para siempre.
7. Después de aprobar un quiz, puedo usar el modo **"Practicar otra vez"**. Ahí sí se muestran las respuestas correctas, pero no cuenta como intento.

## Diseño (respetar el del prototipo)

- Estilo **cuaderno / planner pastel**, colorido y creativo, con fondo blanco con puntitos, título de colores y dibujitos SVG.
- **Nada de fondo oscuro**, porque me cansa la vista.
- Fuentes: Fredoka (títulos), Nunito (texto) y JetBrains Mono (código). Descárgalas en `static/fonts/` para que funcione sin internet.
- El editor de código con estilo VS Code en tema claro, con números de línea, Tab de 4 espacios y sangría automática después de `:`.

## Cómo quiero abrirla

- Un archivo `iniciar.bat` que, con doble clic, active el entorno virtual y abra la app en su ventana de pywebview.
- Explícame cómo crear un acceso directo en el escritorio con un ícono.
- Un `requirements.txt` y un `README.md` en español con: qué es el proyecto, cómo instalarlo paso a paso (`python -m venv .venv`, `pip install -r requirements.txt`), cómo abrirlo y una explicación de la estructura de carpetas y de la base de datos.

## Extra para mi portafolio

- Inicializa un repositorio de **Git** con un `.gitignore` que excluya `.venv/` y `estudio.db` (mis datos no se suben).
- Agrega una página o sección **"Mis estadísticas"** que lea `quiz_intentos` y muestre: quizzes aprobados, porcentaje aprobado al primer intento y temas dominados por semana. Para esa parte escribe la consulta SQL y explícamela línea por línea.

## Forma de trabajar

1. Primero **muéstrame un plan** con la estructura de carpetas y las tablas, y **espera mi aprobación**.
2. Luego construye por partes (base de datos → API → frontend → ventana de escritorio) y, al final de cada parte, explícame lo que hiciste y cómo probarlo.
3. Prueba que todo funcione: crear un comentario, guardar código, fallar un quiz y verificar la espera de 5 minutos, aprobar uno, desbloquear el Nivel 2.
