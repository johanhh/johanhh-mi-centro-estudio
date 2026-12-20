"""
quizzes.py: el banco de preguntas CON sus respuestas correctas.

Este archivo solo lo lee el servidor (Python). El navegador nunca lo ve:
recibe las preguntas y las opciones mezcladas, sin saber cuál es la correcta.
Por eso aquí sí podemos guardar "correcta" sin que se pueda hacer trampa
mirando el código de la página.

Formato: QUIZZES["id-del-tema"] = lista de preguntas, y cada pregunta es
un diccionario con "pregunta", "correcta" y "distractores" (las incorrectas).
En las preguntas, lo que va entre `comillas invertidas` se muestra como código.
"""

QUIZZES = {
    "s1-var": [
        {
            "pregunta": "¿Qué tipo de dato es `\"25\"`?",
            "correcta": "str",
            "distractores": ["int", "float", "bool"],
        },
        {
            "pregunta": "¿Qué imprime `print(type(3.0))`?",
            "correcta": "<class 'float'>",
            "distractores": ["<class 'int'>", "<class 'str'>", "Da error"],
        },
        {
            "pregunta": "¿Qué pasa con `print(\"5\" + 5)`?",
            "correcta": "Da error: no se puede sumar texto con número",
            "distractores": ["Imprime 10", "Imprime 55", "Imprime 5 5"],
        },
    ],
    "s1-if": [
        {
            "pregunta": "Si `x = 7`, ¿qué imprime?\n`if x > 10: print('A')`\n`elif x > 5: print('B')`\n`else: print('C')`",
            "correcta": "B",
            "distractores": ["A", "C", "B y C"],
        },
        {
            "pregunta": "¿Qué operador compara si dos valores son iguales?",
            "correcta": "==",
            "distractores": ["=", "!=", "=>"],
        },
        {
            "pregunta": "Con `edad = 18`, ¿cuál condición es True?",
            "correcta": "edad >= 18",
            "distractores": ["edad > 18", "edad < 18", "edad != 18"],
        },
    ],
    "s1-loop": [
        {
            "pregunta": "¿Qué números produce `range(2, 5)`?",
            "correcta": "2, 3, 4",
            "distractores": ["2, 3, 4, 5", "3, 4, 5", "0, 1, 2, 3, 4"],
        },
        {
            "pregunta": "¿Cuántas veces se repite este ciclo?\n`n = 0`\n`while n < 3:`\n`    n += 1`",
            "correcta": "3",
            "distractores": ["2", "4", "Infinitas"],
        },
        {
            "pregunta": "¿Qué hace `break` dentro de un ciclo?",
            "correcta": "Sale del ciclo de inmediato",
            "distractores": ["Salta a la siguiente vuelta", "Reinicia el ciclo", "Detiene todo el programa"],
        },
    ],
    "s1-fn": [
        {
            "pregunta": "¿Qué devuelve una función que no tiene `return`?",
            "correcta": "None",
            "distractores": ["0", "Un texto vacío", "Da error"],
        },
        {
            "pregunta": "Con `def doble(n): return n * 2`, ¿cuánto vale `doble(doble(3))`?",
            "correcta": "12",
            "distractores": ["6", "9", "Da error"],
        },
        {
            "pregunta": "En `def saludar(nombre):`, ¿qué es `nombre`?",
            "correcta": "Un parámetro",
            "distractores": ["Un valor de retorno", "Un módulo", "Una clase"],
        },
    ],
    "s1-list": [
        {
            "pregunta": "Con `l = [10, 20, 30]`, ¿qué es `l[1]`?",
            "correcta": "20",
            "distractores": ["10", "30", "Da error"],
        },
        {
            "pregunta": "¿Qué hace `l.append(5)`?",
            "correcta": "Agrega 5 al final de la lista",
            "distractores": ["Agrega 5 al inicio", "Borra el 5", "Suma 5 a cada elemento"],
        },
        {
            "pregunta": "¿Qué diferencia hay entre una lista y una tupla?",
            "correcta": "La tupla no se puede modificar",
            "distractores": ["La lista no se puede modificar", "La tupla solo guarda números", "No hay ninguna diferencia"],
        },
    ],
    "s1-dict": [
        {
            "pregunta": "Con `d = {'a': 1, 'b': 2}`, ¿qué es `d['b']`?",
            "correcta": "2",
            "distractores": ["'b'", "1", "Da error"],
        },
        {
            "pregunta": "¿Qué imprime `print(len({1, 1, 2, 3}))`?",
            "correcta": "3",
            "distractores": ["4", "2", "Da error"],
        },
        {
            "pregunta": "¿Cómo agregas la clave 'c' con valor 3 al diccionario `d`?",
            "correcta": "d['c'] = 3",
            "distractores": ["d.append('c', 3)", "d + {'c': 3}", "d.add(3)"],
        },
    ],
    "s1-err": [
        {
            "pregunta": "¿Qué error sale con `int('hola')`?",
            "correcta": "ValueError",
            "distractores": ["TypeError", "NameError", "ZeroDivisionError"],
        },
        {
            "pregunta": "¿Cuándo se ejecuta el bloque `except`?",
            "correcta": "Solo si ocurre un error dentro del try",
            "distractores": ["Siempre", "Nunca", "Antes del try"],
        },
        {
            "pregunta": "¿Qué produce `10 / 0`?",
            "correcta": "ZeroDivisionError",
            "distractores": ["ValueError", "Imprime infinito", "Imprime 0"],
        },
    ],
    "s7-fstr": [
        {
            "pregunta": "Con `n = 3`, ¿qué imprime `print(f\"Tengo {n * 2} temas\")`?",
            "correcta": "Tengo 6 temas",
            "distractores": ["Tengo {n * 2} temas", "Tengo n * 2 temas", "Da error"],
        },
        {
            "pregunta": "¿Qué devuelve `\"a-b-c\".split(\"-\")`?",
            "correcta": "['a', 'b', 'c']",
            "distractores": ["'abc'", "['a-b-c']", "('a', 'b', 'c')"],
        },
        {
            "pregunta": "¿Qué devuelve `\"  Hola \".strip()`?",
            "correcta": "'Hola'",
            "distractores": ["'  Hola'", "'hola'", "'Hola '"],
        },
    ],
    "s7-comp": [
        {
            "pregunta": "¿Qué da `[n * 10 for n in range(3)]`?",
            "correcta": "[0, 10, 20]",
            "distractores": ["[10, 20, 30]", "[0, 1, 2]", "[30]"],
        },
        {
            "pregunta": "¿Qué da `[x for x in [1, 2, 3, 4] if x > 2]`?",
            "correcta": "[3, 4]",
            "distractores": ["[1, 2]", "[2, 3, 4]", "[True, True]"],
        },
        {
            "pregunta": "¿Qué da `[len(p) for p in ['sol', 'luna']]`?",
            "correcta": "[3, 4]",
            "distractores": ["[7]", "['sol', 'luna']", "[1, 1]"],
        },
    ],
    "s7-mod": [
        {
            "pregunta": "Después de `from math import sqrt`, ¿cómo la usas?",
            "correcta": "sqrt(16)",
            "distractores": ["math.sqrt(16)", "import.sqrt(16)", "math(16)"],
        },
        {
            "pregunta": "¿Qué es un módulo?",
            "correcta": "Un archivo .py con código reutilizable",
            "distractores": ["Una variable global", "Un tipo de dato", "Un error de Python"],
        },
        {
            "pregunta": "¿Qué hace `random.randint(1, 6)`?",
            "correcta": "Da un entero al azar entre 1 y 6, incluidos",
            "distractores": ["Da un decimal entre 1 y 6", "Da 6 números al azar", "Da siempre 1"],
        },
    ],
    "s7-date": [
        {
            "pregunta": "¿Qué devuelve `date.today()`?",
            "correcta": "La fecha de hoy",
            "distractores": ["La hora actual en texto", "Solo el año actual", "Un error"],
        },
        {
            "pregunta": "Si restas dos fechas, ¿qué atributo te da el número de días?",
            "correcta": ".days",
            "distractores": [".day", ".count", ".date"],
        },
        {
            "pregunta": "En `\"%d/%m/%Y\"`, ¿qué representa `%m`?",
            "correcta": "El mes",
            "distractores": ["Los minutos", "El día", "El año"],
        },
    ],
    "s7-poo": [
        {
            "pregunta": "¿Cuándo se ejecuta `__init__`?",
            "correcta": "Al crear un objeto de la clase",
            "distractores": ["Al borrar el objeto", "Al importar el archivo", "Nunca, es opcional"],
        },
        {
            "pregunta": "¿Qué es `self` dentro de un método?",
            "correcta": "El objeto con el que se está trabajando",
            "distractores": ["El nombre de la clase", "Una palabra para imprimir", "Un parámetro que se puede quitar sin problema"],
        },
        {
            "pregunta": "Con `t = Tema('SQL', 4)`, ¿cómo lees su nombre?",
            "correcta": "t.nombre",
            "distractores": ["Tema.nombre()", "t['nombre']", "nombre(t)"],
        },
    ],
    "s2-term": [
        {
            "pregunta": "¿Qué comando entra a una carpeta?",
            "correcta": "cd",
            "distractores": ["mkdir", "dir", "run"],
        },
        {
            "pregunta": "¿Qué hace `mkdir datos`?",
            "correcta": "Crea una carpeta llamada datos",
            "distractores": ["Borra la carpeta datos", "Entra a la carpeta datos", "Lista los archivos de datos"],
        },
        {
            "pregunta": "¿Cómo corres el archivo `main.py`?",
            "correcta": "python main.py",
            "distractores": ["run main.py", "open main.py", "cd main.py"],
        },
    ],
    "s2-txt": [
        {
            "pregunta": "¿Qué modo de `open` borra el contenido anterior?",
            "correcta": "\"w\"",
            "distractores": ["\"a\"", "\"r\"", "Ninguno"],
        },
        {
            "pregunta": "¿Por qué se usa `with open(...)`?",
            "correcta": "Para que el archivo se cierre solo",
            "distractores": ["Para abrirlo más rápido", "Para leerlo en mayúsculas", "Porque Python no deja abrirlo de otra forma"],
        },
        {
            "pregunta": "¿Qué devuelve `f.read()`?",
            "correcta": "Todo el contenido como texto",
            "distractores": ["Solo la primera línea", "Una lista de números", "El nombre del archivo"],
        },
    ],
    "s2-csv": [
        {
            "pregunta": "En un CSV, ¿qué separa normalmente las columnas?",
            "correcta": "Comas",
            "distractores": ["Saltos de línea", "Puntos", "Espacios dobles"],
        },
        {
            "pregunta": "Con `csv.DictReader`, ¿cómo llega cada fila?",
            "correcta": "Como un diccionario con los nombres de las columnas",
            "distractores": ["Como un número", "Como una tupla sin nombres", "Como un DataFrame"],
        },
        {
            "pregunta": "Si lees `'1500'` de un CSV y quieres sumarlo, ¿qué haces?",
            "correcta": "Convertirlo con int() o float()",
            "distractores": ["Sumarlo directamente", "Usar str()", "Nada, ya es un número"],
        },
    ],
    "s2-json": [
        {
            "pregunta": "¿Qué función guarda datos en un archivo JSON?",
            "correcta": "json.dump",
            "distractores": ["json.load", "json.read", "json.save"],
        },
        {
            "pregunta": "¿A qué se parece el JSON `{\"a\": 1}` en Python?",
            "correcta": "Un diccionario",
            "distractores": ["Una lista", "Un set", "Una tupla"],
        },
        {
            "pregunta": "¿Para qué sirve `ensure_ascii=False`?",
            "correcta": "Para guardar tildes y ñ tal como son",
            "distractores": ["Para comprimir el archivo", "Para ordenar las claves", "Para borrar lo anterior"],
        },
    ],
    "s2-pip": [
        {
            "pregunta": "¿Qué hace `pip install pandas`?",
            "correcta": "Instala la librería pandas",
            "distractores": ["Crea un entorno virtual", "Actualiza Python", "Abre pandas"],
        },
        {
            "pregunta": "¿Para qué sirve un entorno virtual?",
            "correcta": "Aislar las librerías de cada proyecto",
            "distractores": ["Hacer Python más rápido", "Guardar el código en la nube", "Correr Python sin instalarlo"],
        },
        {
            "pregunta": "¿Qué guarda `requirements.txt`?",
            "correcta": "La lista de librerías que usa el proyecto",
            "distractores": ["El código principal", "Las contraseñas", "El historial de Git"],
        },
    ],
    "s2-git": [
        {
            "pregunta": "¿Qué es un commit?",
            "correcta": "Una foto guardada de tus cambios",
            "distractores": ["Subir el código a GitHub", "Crear un repositorio", "Borrar cambios"],
        },
        {
            "pregunta": "¿Qué comando sube tus commits a GitHub?",
            "correcta": "git push",
            "distractores": ["git add", "git commit", "git init"],
        },
        {
            "pregunta": "¿Cuál es el orden correcto?",
            "correcta": "add → commit → push",
            "distractores": ["commit → add → push", "push → add → commit", "add → push → commit"],
        },
    ],
    "s2-jup": [
        {
            "pregunta": "¿Qué ventaja tiene un notebook de Jupyter?",
            "correcta": "Correr el código por partes y ver resultados al instante",
            "distractores": ["Que no necesita Python", "Que siempre es más rápido que un .py", "Que no deja cometer errores"],
        },
        {
            "pregunta": "¿Qué es Google Colab?",
            "correcta": "Jupyter en el navegador, sin instalar nada",
            "distractores": ["Un editor de texto de Google", "Una base de datos", "Un curso de Python"],
        },
        {
            "pregunta": "Para un programa completo que otras personas van a ejecutar, ¿qué usas?",
            "correcta": "Un archivo .py en VS Code",
            "distractores": ["Siempre un notebook", "Un Excel", "Un CSV"],
        },
    ],
    "s3-sel": [
        {
            "pregunta": "¿Qué trae `SELECT * FROM productos`?",
            "correcta": "Todas las columnas de productos",
            "distractores": ["Solo la primera columna", "La cantidad de filas", "Nada, porque falta WHERE"],
        },
        {
            "pregunta": "¿Qué parte de la consulta filtra filas?",
            "correcta": "WHERE",
            "distractores": ["SELECT", "FROM", "ORDER BY"],
        },
        {
            "pregunta": "¿Cómo filtras los productos de la categoría 'aseo'?",
            "correcta": "WHERE categoria = 'aseo'",
            "distractores": ["WHERE categoria == aseo", "FILTER categoria 'aseo'", "SELECT 'aseo'"],
        },
    ],
    "s3-ord": [
        {
            "pregunta": "¿Qué hace `ORDER BY precio DESC`?",
            "correcta": "Ordena de mayor a menor precio",
            "distractores": ["Ordena de menor a mayor", "Borra los precios", "Agrupa por precio"],
        },
        {
            "pregunta": "¿Qué hace `LIMIT 3`?",
            "correcta": "Trae solo 3 filas",
            "distractores": ["Trae 3 columnas", "Salta 3 filas", "Divide en 3 grupos"],
        },
        {
            "pregunta": "Para el producto más barato, ¿qué combinas?",
            "correcta": "ORDER BY precio ASC LIMIT 1",
            "distractores": ["ORDER BY precio DESC LIMIT 1", "WHERE precio LIMIT 1", "GROUP BY precio"],
        },
    ],
    "s3-grp": [
        {
            "pregunta": "¿Qué hace `COUNT(*)`?",
            "correcta": "Cuenta filas",
            "distractores": ["Suma valores", "Saca el promedio", "Cuenta columnas"],
        },
        {
            "pregunta": "Para el total gastado por categoría, ¿qué usas?",
            "correcta": "SUM(valor) con GROUP BY categoria",
            "distractores": ["COUNT(valor) sin GROUP BY", "AVG(categoria)", "ORDER BY categoria"],
        },
        {
            "pregunta": "¿Qué devuelve `AVG(nota)`?",
            "correcta": "El promedio de las notas",
            "distractores": ["La nota más alta", "Cuántas notas hay", "La suma de las notas"],
        },
    ],
    "s3-join": [
        {
            "pregunta": "¿Para qué sirve JOIN?",
            "correcta": "Unir tablas por una columna en común",
            "distractores": ["Ordenar resultados", "Borrar duplicados", "Crear tablas"],
        },
        {
            "pregunta": "En `ON p.cliente_id = c.id`, ¿qué se indica?",
            "correcta": "Qué columnas conectan las dos tablas",
            "distractores": ["Qué columnas mostrar", "Cómo ordenar", "Qué filas borrar"],
        },
        {
            "pregunta": "Con INNER JOIN, un pedido cuyo cliente no existe…",
            "correcta": "No aparece en el resultado",
            "distractores": ["Aparece con el cliente vacío", "Da error", "Aparece dos veces"],
        },
    ],
    "s3-crt": [
        {
            "pregunta": "¿Qué comando agrega filas a una tabla?",
            "correcta": "INSERT INTO",
            "distractores": ["CREATE TABLE", "SELECT", "ADD ROW"],
        },
        {
            "pregunta": "¿Qué garantiza PRIMARY KEY?",
            "correcta": "Que cada fila tenga un identificador único",
            "distractores": ["Que la tabla sea más rápida", "Que no haya textos", "Que la tabla no se pueda borrar"],
        },
        {
            "pregunta": "¿Qué tipo usarías para guardar un nombre en SQLite?",
            "correcta": "TEXT",
            "distractores": ["INTEGER", "REAL", "BOOLEAN"],
        },
    ],
    "s8-case": [
        {
            "pregunta": "¿Qué es CASE WHEN en SQL?",
            "correcta": "Un if que crea valores según condiciones",
            "distractores": ["Un tipo de JOIN", "Una forma de ordenar", "Una función de suma"],
        },
        {
            "pregunta": "¿Con qué palabra termina un CASE?",
            "correcta": "END",
            "distractores": ["STOP", "CLOSE", "DONE"],
        },
        {
            "pregunta": "Si ningún WHEN se cumple y no hay ELSE, ¿qué devuelve?",
            "correcta": "NULL",
            "distractores": ["0", "Un error", "El valor del primer WHEN"],
        },
    ],
    "s8-having": [
        {
            "pregunta": "¿Cuándo filtra HAVING?",
            "correcta": "Después de agrupar",
            "distractores": ["Antes de agrupar", "Solo dentro de un JOIN", "Nunca se usa con GROUP BY"],
        },
        {
            "pregunta": "Para ver solo las categorías con más de 5 gastos, ¿qué usas?",
            "correcta": "HAVING COUNT(*) > 5",
            "distractores": ["WHERE COUNT(*) > 5", "LIMIT 5", "ORDER BY 5"],
        },
        {
            "pregunta": "¿Se pueden usar WHERE y HAVING en la misma consulta?",
            "correcta": "Sí: WHERE filtra filas y HAVING filtra grupos",
            "distractores": ["No, nunca", "Solo si no hay GROUP BY", "Solo con JOIN"],
        },
    ],
    "s8-sub": [
        {
            "pregunta": "¿Qué es una subconsulta?",
            "correcta": "Una consulta dentro de otra",
            "distractores": ["Una tabla temporal en disco", "Un índice", "Un JOIN más rápido"],
        },
        {
            "pregunta": "¿Qué trae `WHERE precio > (SELECT AVG(precio) FROM productos)`?",
            "correcta": "Los productos más caros que el promedio",
            "distractores": ["Solo el promedio", "Los más baratos", "Todos los productos"],
        },
        {
            "pregunta": "¿Dónde puede ir una subconsulta?",
            "correcta": "En WHERE, en FROM o en SELECT",
            "distractores": ["Solo en WHERE", "Solo en ORDER BY", "Solo dentro de un JOIN"],
        },
    ],
    "s8-cte": [
        {
            "pregunta": "¿Qué hace WITH?",
            "correcta": "Le da nombre a una consulta para usarla después",
            "distractores": ["Crea una tabla permanente", "Borra una tabla", "Une dos bases de datos"],
        },
        {
            "pregunta": "¿Una CTE queda guardada en la base de datos?",
            "correcta": "No, solo existe durante esa consulta",
            "distractores": ["Sí, para siempre", "Solo si se llama temp", "Solo en PostgreSQL"],
        },
        {
            "pregunta": "¿Cuál es la ventaja principal de una CTE?",
            "correcta": "Que las consultas largas se lean más fácil",
            "distractores": ["Que la consulta siempre sea más rápida", "Evitar escribir SELECT", "Quitar duplicados"],
        },
    ],
    "s8-win": [
        {
            "pregunta": "¿Qué diferencia a una función de ventana de GROUP BY?",
            "correcta": "No junta las filas en una sola",
            "distractores": ["Solo funciona con texto", "Borra filas", "Siempre es más lenta"],
        },
        {
            "pregunta": "¿Qué hace `PARTITION BY categoria`?",
            "correcta": "Calcula por separado para cada categoría",
            "distractores": ["Ordena por categoría", "Filtra una sola categoría", "Crea una tabla por categoría"],
        },
        {
            "pregunta": "Si dos valores empatan en el primer puesto, `RANK()` da…",
            "correcta": "1 y 1, y el siguiente es 3",
            "distractores": ["1 y 2", "1 y 1, y el siguiente es 2", "Un error"],
        },
    ],
    "s8-pg": [
        {
            "pregunta": "¿Qué es PostgreSQL?",
            "correcta": "Una base de datos profesional y gratuita",
            "distractores": ["Un lenguaje de programación", "Un editor de código", "Un tipo de gráfica"],
        },
        {
            "pregunta": "¿Para qué sirve DBeaver?",
            "correcta": "Conectarte a bases de datos y escribir SQL",
            "distractores": ["Programar en Python", "Hacer dashboards", "Controlar versiones"],
        },
        {
            "pregunta": "¿Por qué una empresa usaría PostgreSQL en vez de SQLite?",
            "correcta": "Aguanta muchos usuarios y muchos datos a la vez",
            "distractores": ["Porque no usa SQL", "Porque es un archivo más pequeño", "Porque no necesita servidor"],
        },
    ],
    "s4-np": [
        {
            "pregunta": "¿Qué da `np.array([1, 2, 3]) * 2`?",
            "correcta": "[2 4 6]",
            "distractores": ["[1 2 3 1 2 3]", "6", "Un error"],
        },
        {
            "pregunta": "¿Cuál es la ventaja principal de NumPy?",
            "correcta": "Calcula sobre todos los números a la vez",
            "distractores": ["Guarda texto mejor", "Hace gráficas", "Reemplaza a SQL"],
        },
        {
            "pregunta": "¿Qué hace `arr.mean()`?",
            "correcta": "Saca el promedio",
            "distractores": ["Saca el mayor", "Ordena", "Cuenta los elementos"],
        },
    ],
    "s4-df": [
        {
            "pregunta": "¿Qué es un DataFrame?",
            "correcta": "Una tabla con filas y columnas",
            "distractores": ["Una sola columna", "Un gráfico", "Un archivo CSV"],
        },
        {
            "pregunta": "¿Qué devuelve `df['precio']`?",
            "correcta": "Una Series",
            "distractores": ["Un DataFrame de una fila", "Una lista de Python", "Un número"],
        },
        {
            "pregunta": "¿Cómo se importa pandas normalmente?",
            "correcta": "import pandas as pd",
            "distractores": ["import pd", "from pandas import *all", "include pandas"],
        },
    ],
    "s4-read": [
        {
            "pregunta": "¿Qué muestra `df.head()`?",
            "correcta": "Las primeras 5 filas",
            "distractores": ["Las últimas filas", "Solo los nombres de las columnas", "El promedio"],
        },
        {
            "pregunta": "¿Qué te dice `df.info()`?",
            "correcta": "Las columnas, sus tipos y los valores no nulos",
            "distractores": ["Solo el número de filas", "Las gráficas", "Los duplicados"],
        },
        {
            "pregunta": "¿Qué es `df.shape`?",
            "correcta": "(filas, columnas)",
            "distractores": ["Una función que cambia la forma de la tabla", "Un dibujo de la tabla", "El tipo de cada columna"],
        },
    ],
    "s4-filt": [
        {
            "pregunta": "¿Qué devuelve `df[df['edad'] > 30]`?",
            "correcta": "Las filas con edad mayor a 30",
            "distractores": ["La columna edad", "Un solo True o False", "El número 30"],
        },
        {
            "pregunta": "¿Qué símbolo significa 'y' entre condiciones en pandas?",
            "correcta": "&",
            "distractores": ["and", "&&", "+"],
        },
        {
            "pregunta": "¿Qué hace `df.loc[filas, ['a', 'b']]`?",
            "correcta": "Elige esas filas y solo las columnas a y b",
            "distractores": ["Borra las columnas a y b", "Ordena por a y b", "Cambia los nombres a y b"],
        },
    ],
    "s4-clean": [
        {
            "pregunta": "¿Qué hace `df.isna().sum()`?",
            "correcta": "Cuenta los vacíos de cada columna",
            "distractores": ["Suma todos los valores", "Borra los vacíos", "Rellena con ceros"],
        },
        {
            "pregunta": "¿Qué hace `drop_duplicates()`?",
            "correcta": "Quita filas repetidas",
            "distractores": ["Quita columnas", "Quita vacíos", "Duplica la tabla"],
        },
        {
            "pregunta": "¿Qué hace `fillna(0)`?",
            "correcta": "Rellena los vacíos con 0",
            "distractores": ["Borra las filas que tienen 0", "Cuenta los ceros", "Cambia todo a 0"],
        },
    ],
    "s4-agg": [
        {
            "pregunta": "`df.groupby('ciudad')['venta'].sum()` equivale en SQL a…",
            "correcta": "SELECT ciudad, SUM(venta) … GROUP BY ciudad",
            "distractores": ["SELECT SUM(ciudad)", "ORDER BY ciudad", "JOIN ciudad"],
        },
        {
            "pregunta": "¿Qué devuelve `.agg(['count', 'mean'])` después de un groupby?",
            "correcta": "El conteo y el promedio de cada grupo",
            "distractores": ["Solo el conteo total", "Una gráfica", "Los datos sin cambios"],
        },
        {
            "pregunta": "¿Cómo ordenas el resultado de mayor a menor?",
            "correcta": "sort_values(ascending=False)",
            "distractores": ["order_by(desc)", "sort(desc=True)", "reverse()"],
        },
    ],
    "s4-merge": [
        {
            "pregunta": "¿A qué se parece `pd.merge` en SQL?",
            "correcta": "JOIN",
            "distractores": ["GROUP BY", "WHERE", "UNION"],
        },
        {
            "pregunta": "Con `how='left'`, ¿qué filas se mantienen?",
            "correcta": "Todas las de la tabla de la izquierda",
            "distractores": ["Solo las que coinciden", "Todas las de la derecha", "Ninguna"],
        },
        {
            "pregunta": "¿Qué indican `left_on` y `right_on`?",
            "correcta": "Las columnas que conectan cada tabla",
            "distractores": ["El orden de las filas", "Qué columnas borrar", "Cómo se llama el resultado"],
        },
    ],
    "s4-fechas": [
        {
            "pregunta": "¿Qué hace `pd.to_datetime`?",
            "correcta": "Convierte texto en fechas",
            "distractores": ["Da la fecha de hoy", "Borra fechas", "Ordena por fecha"],
        },
        {
            "pregunta": "¿Cómo sacas el año de una columna de fechas?",
            "correcta": "df['fecha'].dt.year",
            "distractores": ["df['fecha'].year()", "df.year['fecha']", "year(df)"],
        },
        {
            "pregunta": "¿Por qué conviertes a fecha antes de analizar?",
            "correcta": "Para poder agrupar y comparar por tiempo",
            "distractores": ["Porque pandas no lee texto", "Para que el archivo pese menos", "No hace falta nunca"],
        },
    ],
    "s5-mpl": [
        {
            "pregunta": "¿Qué función dibuja barras?",
            "correcta": "plt.bar",
            "distractores": ["plt.plot", "plt.scatter", "plt.pie"],
        },
        {
            "pregunta": "¿Qué hace `plt.ylabel('Unidades')`?",
            "correcta": "Le pone nombre al eje vertical",
            "distractores": ["Le pone el título", "Cambia el color", "Muestra la gráfica"],
        },
        {
            "pregunta": "¿Qué hace `plt.show()`?",
            "correcta": "Muestra la gráfica",
            "distractores": ["La guarda en un archivo", "La borra", "Crea los datos"],
        },
    ],
    "s5-charts": [
        {
            "pregunta": "Para ver cómo cambian las ventas mes a mes, ¿qué gráfica usas?",
            "correcta": "Líneas",
            "distractores": ["Torta", "Dispersión", "Una tabla"],
        },
        {
            "pregunta": "Para comparar las ventas de 5 ciudades…",
            "correcta": "Barras",
            "distractores": ["Dispersión", "Líneas", "Histograma"],
        },
        {
            "pregunta": "Para ver si la estatura se relaciona con el peso…",
            "correcta": "Dispersión",
            "distractores": ["Barras", "Torta", "Líneas"],
        },
    ],
    "s5-bi": [
        {
            "pregunta": "¿Qué es un dashboard?",
            "correcta": "Un tablero con varias gráficas e indicadores interactivos",
            "distractores": ["Una tabla de Excel", "Un tipo de base de datos", "Un script de Python"],
        },
        {
            "pregunta": "¿Para qué sirve un filtro en un dashboard?",
            "correcta": "Para ver solo una parte de los datos, como una ciudad",
            "distractores": ["Para borrar datos", "Para cambiar los colores", "Para exportar a PDF"],
        },
        {
            "pregunta": "¿Hay que programar mucho en Power BI?",
            "correcta": "No, casi todo se arma arrastrando",
            "distractores": ["Sí, todo es código", "Solo funciona con Python", "Solo funciona con SQL"],
        },
    ],
    "s5-story": [
        {
            "pregunta": "¿Con qué debe empezar un buen análisis?",
            "correcta": "Con una pregunta clara",
            "distractores": ["Con muchas gráficas", "Con el código", "Con los datos sin limpiar"],
        },
        {
            "pregunta": "¿Qué debe acompañar cada hallazgo?",
            "correcta": "Una evidencia, como un número o una gráfica",
            "distractores": ["Una opinión", "Un chiste", "El código completo"],
        },
        {
            "pregunta": "¿Cómo termina una buena historia con datos?",
            "correcta": "Con una conclusión o recomendación",
            "distractores": ["Con preguntas sin responder", "Con la tabla de datos completa", "Con el código fuente"],
        },
    ],
    "s9-cent": [
        {
            "pregunta": "¿Cuál es la mediana de 2, 3 y 100?",
            "correcta": "3",
            "distractores": ["35", "2", "100"],
        },
        {
            "pregunta": "¿Qué medida se ve más afectada por un valor extremo?",
            "correcta": "La media",
            "distractores": ["La mediana", "La moda", "Ninguna"],
        },
        {
            "pregunta": "¿Cuál es la moda de 1, 2, 2, 3?",
            "correcta": "2",
            "distractores": ["1", "2,5", "3"],
        },
    ],
    "s9-disp": [
        {
            "pregunta": "Una desviación estándar pequeña significa que los datos…",
            "correcta": "Están cerca del promedio",
            "distractores": ["Están muy regados", "Tienen errores", "Son negativos"],
        },
        {
            "pregunta": "¿Qué es el percentil 50?",
            "correcta": "La mediana",
            "distractores": ["El promedio", "El valor máximo", "La moda"],
        },
        {
            "pregunta": "Si quedaste en el percentil 90 de un examen…",
            "correcta": "Te fue mejor que al 90% de los demás",
            "distractores": ["Sacaste 90 puntos", "Respondiste bien el 90%", "El 90% te superó"],
        },
    ],
    "s9-dist": [
        {
            "pregunta": "¿Qué forma tiene una distribución normal?",
            "correcta": "De campana",
            "distractores": ["De línea recta", "De escalera", "De U"],
        },
        {
            "pregunta": "¿Qué es un valor atípico?",
            "correcta": "Un dato muy alejado del resto",
            "distractores": ["El promedio", "Un dato vacío", "Un dato duplicado"],
        },
        {
            "pregunta": "Antes de borrar un valor atípico, ¿qué haces?",
            "correcta": "Investigar si es un error o un caso real",
            "distractores": ["Borrarlo siempre", "Duplicarlo", "Cambiarlo por 0"],
        },
    ],
    "s9-corr": [
        {
            "pregunta": "¿Qué significa una correlación de 0,9?",
            "correcta": "Una relación positiva fuerte",
            "distractores": ["Que una variable causa la otra", "Que no hay relación", "Una relación negativa fuerte"],
        },
        {
            "pregunta": "Una correlación de -0,8 indica que…",
            "correcta": "Cuando una sube, la otra tiende a bajar",
            "distractores": ["No hay relación", "Las dos suben juntas", "Hay un error en los datos"],
        },
        {
            "pregunta": "Si A y B tienen correlación alta…",
            "correcta": "Se mueven juntas, pero eso no prueba que una cause la otra",
            "distractores": ["A causa B", "B causa A", "Son la misma variable"],
        },
    ],
    "s10-excel": [
        {
            "pregunta": "¿Para qué sirve una tabla dinámica?",
            "correcta": "Para resumir datos por categorías rápidamente",
            "distractores": ["Para dibujar mapas", "Para escribir macros", "Para proteger el archivo"],
        },
        {
            "pregunta": "¿Qué hace BUSCARX?",
            "correcta": "Trae un dato de otra tabla según un valor",
            "distractores": ["Suma con condiciones", "Cuenta celdas vacías", "Ordena columnas"],
        },
        {
            "pregunta": "Para sumar solo las ventas de Bogotá, ¿qué usas?",
            "correcta": "SUMAR.SI.CONJUNTO",
            "distractores": ["BUSCARX", "CONTAR", "PROMEDIO"],
        },
    ],
    "s10-pbi": [
        {
            "pregunta": "¿Qué es DAX?",
            "correcta": "El lenguaje de fórmulas de Power BI",
            "distractores": ["Una base de datos", "Un tipo de gráfica", "Un archivo de Excel"],
        },
        {
            "pregunta": "Una medida en Power BI…",
            "correcta": "Se recalcula según los filtros que tengas activos",
            "distractores": ["Es una columna fija", "Es una tabla nueva", "Es una imagen"],
        },
        {
            "pregunta": "¿Qué hace CALCULATE?",
            "correcta": "Calcula una medida aplicando filtros",
            "distractores": ["Crea una tabla", "Siempre borra los filtros", "Importa datos"],
        },
    ],
    "s10-api": [
        {
            "pregunta": "¿Qué significa el código 404?",
            "correcta": "Que no se encontró lo que pediste",
            "distractores": ["Que todo salió bien", "Que el servidor se cayó", "Que no tienes internet"],
        },
        {
            "pregunta": "¿Qué hace `r.json()`?",
            "correcta": "Convierte la respuesta en datos de Python",
            "distractores": ["Guarda un archivo", "Envía datos", "Cierra la conexión"],
        },
        {
            "pregunta": "¿Qué es una API?",
            "correcta": "Una forma de pedirle datos a otro sistema",
            "distractores": ["Un lenguaje de programación", "Una base de datos local", "Un navegador"],
        },
    ],
    "s11-ml": [
        {
            "pregunta": "Predecir el precio de una casa con datos de casas ya vendidas es…",
            "correcta": "Aprendizaje supervisado",
            "distractores": ["Aprendizaje no supervisado", "No es machine learning", "Estadística descriptiva"],
        },
        {
            "pregunta": "Agrupar clientes sin saber los grupos de antemano es…",
            "correcta": "Aprendizaje no supervisado",
            "distractores": ["Aprendizaje supervisado", "Una regresión", "Un dashboard"],
        },
        {
            "pregunta": "¿Qué necesita un modelo para aprender?",
            "correcta": "Datos que tengan patrones",
            "distractores": ["Solo código", "Un dashboard", "Internet"],
        },
    ],
    "s11-reg": [
        {
            "pregunta": "¿Para qué separas los datos en entrenamiento y prueba?",
            "correcta": "Para medir el modelo con datos que no ha visto",
            "distractores": ["Para entrenar más rápido", "Para tener dos modelos", "Para borrar datos malos"],
        },
        {
            "pregunta": "Una regresión lineal predice…",
            "correcta": "Un número",
            "distractores": ["Siempre una categoría", "Grupos", "Imágenes"],
        },
        {
            "pregunta": "¿Qué hace `.fit(X, y)`?",
            "correcta": "Entrena el modelo",
            "distractores": ["Hace predicciones", "Dibuja la recta", "Limpia los datos"],
        },
    ],
    "s11-etl": [
        {
            "pregunta": "¿Qué significa ETL?",
            "correcta": "Extraer, Transformar y Cargar",
            "distractores": ["Editar, Tabular y Listar", "Enviar, Tomar y Leer", "Excel, Tablas y Links"],
        },
        {
            "pregunta": "¿En qué paso se limpian los datos?",
            "correcta": "Transformar",
            "distractores": ["Extraer", "Cargar", "En ninguno"],
        },
        {
            "pregunta": "¿Quién se especializa en construir ETLs?",
            "correcta": "Un ingeniero de datos",
            "distractores": ["Un diseñador gráfico", "Un contador", "Un community manager"],
        },
    ],
}
