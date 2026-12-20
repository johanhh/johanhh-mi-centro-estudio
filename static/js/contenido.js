/* =====================================================================
   contenido.js: los 11 niveles con sus temas, explicaciones y ejemplos.
   OJO: aquí NO están las respuestas de los quizzes. Esas viven solo en
   el servidor (quizzes.py), para que no se puedan ver con F12.
   Si agregas un tema aquí, agrégalo también en contenido.py.
   Campos de cada tema: k = clave, n = nombre, e = explicación,
   l = lenguaje del ejemplo, x = ejemplo, q = pregunta para pensar,
   h = es una herramienta, opt = es opcional.
   ===================================================================== */
window.RUTA = (() => {
const C=String.raw;
const R=[
{id:'s1',name:'Python básico',c:'#9b7be0',s:'#efe8fc',d:'#5b3fb0',why:'La base de todo. Sin esto, nada de lo demás tiene sentido.',reto:'Escribe una función que reciba una lista de números y devuelva el mayor, sin usar max().',topics:[
 {k:'var',n:'Variables y tipos de datos',e:'Una variable es una caja con nombre donde guardas un valor. Los tipos básicos son: int (números enteros), float (con decimales), str (texto, siempre entre comillas) y bool (True o False). Con type() le preguntas a Python qué tipo es algo.',l:'python',x:C`nombre = "Ana"        # str  -> texto
edad = 22             # int  -> entero
estatura = 1.68       # float -> decimal
estudiando = True     # bool -> verdadero/falso

print(type(edad))     # <class 'int'>
print(nombre + " tiene " + str(edad) + " años")`,q:'¿Qué imprime print("5" + "5")? ¿Y print(5 + 5)? ¿Por qué dan resultados distintos?'},
 {k:'if',n:'Condicionales: if, elif, else',e:'Permiten que tu programa tome decisiones. if revisa una condición y, si es True, ejecuta su bloque. elif revisa otra condición si la anterior falló, y else es el "si nada de lo anterior se cumplió". Los 4 espacios de sangría marcan qué está dentro de cada bloque.',l:'python',x:C`nota = 3.8

if nota >= 4.5:
    print("Excelente")
elif nota >= 3.0:
    print("Aprobaste")
else:
    print("Perdiste")`,q:'Si nota = 4.5, ¿qué se imprime? ¿Y qué pasaría si pones primero la condición nota >= 3.0?'},
 {k:'loop',n:'Ciclos: for y while',e:'for recorre uno por uno los elementos de algo (una lista, un texto o un range). while repite mientras una condición sea True, así que cuidado con los ciclos infinitos. break sale del ciclo y continue salta a la siguiente vuelta.',l:'python',x:C`for i in range(1, 4):
    print("Vuelta", i)

contador = 3
while contador > 0:
    print(contador)
    contador -= 1
print("¡Despegue!")`,q:'¿Cuántas veces se imprime "Vuelta" con range(1, 4)? ¿Qué pasaría si borras la línea contador -= 1?'},
 {k:'fn',n:'Funciones y parámetros',e:'Una función es un bloque de código con nombre que puedes reutilizar. Recibe parámetros (los datos de entrada) y devuelve un resultado con return. Si no tiene return, devuelve None.',l:'python',x:C`def area_rectangulo(base, altura):
    return base * altura

resultado = area_rectangulo(4, 5)
print(resultado)  # 20`,q:'¿Cuál es la diferencia entre usar print() y usar return dentro de una función?'},
 {k:'list',n:'Listas y tuplas',e:'Una lista guarda varios valores en orden y la puedes modificar: agregar con append, quitar con remove o cambiar por posición. Las posiciones (índices) empiezan en 0 y -1 es el último. Una tupla es parecida, pero no se puede cambiar.',l:'python',x:C`frutas = ["mango", "fresa", "lulo"]
frutas.append("guayaba")

print(frutas[0])    # mango
print(frutas[-1])   # guayaba
print(len(frutas))  # 4

punto = (3, 7)      # tupla: no se modifica`,q:'Si frutas tiene 4 elementos, ¿qué pasa con frutas[4]? ¿Por qué?'},
 {k:'dict',n:'Diccionarios y sets',e:'Un diccionario guarda pares clave: valor, como una ficha. Buscas los datos por su clave, no por su posición. Un set guarda elementos sin repetir y sin orden, ideal para quitar duplicados.',l:'python',x:C`video = {"titulo": "Listas en Python", "minutos": 12, "visto": False}
print(video["titulo"])
video["visto"] = True

colores = {"rojo", "azul", "rojo"}
print(colores)  # {'rojo', 'azul'}`,q:'¿Cómo guardarías muchos videos, cada uno con su título y su link? Escríbelo en el bloque de código.'},
 {k:'err',n:'Manejo de errores: try / except',e:'Cuando algo falla, Python lanza una excepción y el programa se detiene. Con try / except atrapas ese error y decides qué hacer, en vez de que todo se caiga.',l:'python',x:C`try:
    edad = int(input("Tu edad: "))
    print("El próximo año tendrás", edad + 1)
except ValueError:
    print("Eso no es un número")`,q:'Si el usuario escribe "hola" y no tuvieras el try, ¿qué error saldría?'}
]},
{id:'s2',name:'Archivos y herramientas',c:'#4fa3e0',s:'#e4f2fc',d:'#1d6aa6',why:'Tus programas aprenden a guardar y leer información, y tú aprendes a guardar tu código.',reto:'Guarda tus 5 videos favoritos en un archivo JSON y escribe un programa que los vuelva a leer.',topics:[
 {k:'txt',n:'Leer y escribir archivos de texto',e:'open() abre un archivo: "r" para leer, "w" para escribir (borra lo que había) y "a" para agregar al final. Si lo usas con with, el archivo se cierra solo.',l:'python',x:C`with open("diario.txt", "a", encoding="utf-8") as f:
    f.write("Hoy aprendí ciclos\n")

with open("diario.txt", encoding="utf-8") as f:
    print(f.read())`,q:'¿Qué diferencia hay entre abrir un archivo con "w" y con "a"?'},
 {k:'csv',n:'Archivos CSV',e:'Un CSV es una tabla guardada como texto: cada línea es una fila y las columnas van separadas por comas. Excel los abre. El módulo csv los lee fila por fila.',l:'python',x:C`import csv

with open("gastos.csv", encoding="utf-8") as f:
    for fila in csv.DictReader(f):
        print(fila["categoria"], fila["valor"])`,q:'Lo que lee el módulo csv llega como texto. ¿Qué tendrías que hacer para poder sumar los valores?'},
 {k:'json',n:'Archivos JSON',e:'JSON guarda datos con forma de diccionarios y listas. Es el formato que usan casi todas las APIs y apps. json.dump guarda y json.load lee.',l:'python',x:C`import json

videos = [{"titulo": "Variables", "link": "https://youtu.be/..."}]

with open("videos.json", "w", encoding="utf-8") as f:
    json.dump(videos, f, ensure_ascii=False, indent=2)

with open("videos.json", encoding="utf-8") as f:
    print(json.load(f))`,q:'¿Qué tipo de dato de Python se parece más a un objeto JSON?'},
 {k:'pip',n:'pip y entornos virtuales',e:'pip instala librerías que otras personas crearon, como pandas. Un entorno virtual es una carpeta aislada con las librerías de un solo proyecto, para que no choquen con las de otros.',l:'bash',x:C`python -m venv .venv
.venv\Scripts\activate        # en Windows
pip install pandas
pip freeze > requirements.txt`,q:'¿Para qué sirve el archivo requirements.txt cuando otra persona quiere correr tu proyecto?'},
 {k:'git',n:'Git y GitHub básico',e:'Git guarda el historial de tu código como fotos (commits). GitHub es la nube donde lo subes y donde lo ven los reclutadores. El flujo básico es: add, luego commit y luego push.',l:'bash',x:C`git init
git add .
git commit -m "Primera versión de mi app"
git push origin main`,q:'¿Qué diferencia hay entre Git y GitHub?'}
]},
{id:'s3',name:'SQL',c:'#3fb57a',s:'#e2f6ea',d:'#1f7a4c',why:'El idioma de las bases de datos. Es lo que más piden en los trabajos de datos.',reto:'Crea una tabla de gastos en SQLite y saca cuánto gastaste por categoría.',topics:[
 {k:'sel',n:'SELECT y WHERE',e:'SELECT elige qué columnas quieres ver, FROM dice de qué tabla y WHERE filtra solo las filas que cumplen una condición.',l:'sql',x:C`SELECT nombre, precio
FROM productos
WHERE precio > 10000;`,q:'¿Cómo traerías todas las columnas de la tabla productos?'},
 {k:'ord',n:'ORDER BY y LIMIT',e:'ORDER BY ordena los resultados: ASC de menor a mayor y DESC de mayor a menor. LIMIT dice cuántas filas traer.',l:'sql',x:C`SELECT nombre, precio
FROM productos
ORDER BY precio DESC
LIMIT 5;`,q:'Explica en palabras normales qué devuelve esta consulta.'},
 {k:'grp',n:'GROUP BY y funciones de agregación',e:'GROUP BY junta las filas que comparten un valor y les aplica una función: COUNT cuenta, SUM suma, AVG promedia y MAX / MIN buscan el mayor o el menor.',l:'sql',x:C`SELECT categoria, SUM(valor) AS total
FROM gastos
GROUP BY categoria;`,q:'¿Cómo sacarías cuántos gastos hay por categoría, en vez del total?'},
 {k:'join',n:'JOIN entre tablas',e:'JOIN une dos tablas usando una columna que tienen en común, como el id de un cliente.',l:'sql',x:C`SELECT p.id, c.nombre, p.total
FROM pedidos p
JOIN clientes c ON p.cliente_id = c.id;`,q:'¿Por qué los clientes se guardan en otra tabla en vez de repetir su nombre en cada pedido?'},
 {k:'crt',n:'Crear tablas e insertar datos',e:'CREATE TABLE define las columnas y sus tipos, e INSERT agrega filas. SQLite ya viene incluido en Python, sin instalar nada.',l:'sql',x:C`CREATE TABLE gastos (
  id INTEGER PRIMARY KEY,
  categoria TEXT,
  valor INTEGER
);

INSERT INTO gastos (categoria, valor)
VALUES ('comida', 15000);`,q:'¿Para qué sirve PRIMARY KEY?'}
]},
{id:'s4',name:'Pandas',c:'#ee6f9c',s:'#fde7ef',d:'#b23a68',why:'Analizar miles de filas de datos con pocas líneas de Python.',reto:'Descarga un dataset de Kaggle o datos.gov.co y responde 3 preguntas sobre él usando pandas.',topics:[
 {k:'df',n:'Series y DataFrames',e:'Una Series es una columna con nombre. Un DataFrame es una tabla completa, como una hoja de Excel, hecha de varias Series.',l:'python',x:C`import pandas as pd

df = pd.DataFrame({
    "producto": ["arroz", "leche", "pan"],
    "precio": [4200, 3800, 2500],
})
print(df)
print(df["precio"].mean())`,q:'¿Qué tipo de objeto es df["precio"]?'},
 {k:'read',n:'Leer un CSV y explorar los datos',e:'pd.read_csv carga un archivo. head() muestra las primeras filas, info() las columnas y sus tipos, y describe() da estadísticas rápidas.',l:'python',x:C`df = pd.read_csv("ventas.csv")

print(df.head())
df.info()
print(df.describe())`,q:'¿Qué es lo primero que harías al abrir un dataset nuevo, y por qué?'},
 {k:'filt',n:'Filtrar y seleccionar',e:'Filtras poniendo una condición dentro de corchetes. & significa "y", | significa "o", y cada condición va entre paréntesis. Con loc eliges filas y columnas al tiempo.',l:'python',x:C`caros = df[df["precio"] > 4000]

bogota = df[(df["ciudad"] == "Bogotá") & (df["precio"] > 4000)]

print(df.loc[df["precio"] > 4000, ["producto", "precio"]])`,q:'¿Por qué cada condición va entre paréntesis cuando usas &?'},
 {k:'clean',n:'Limpiar datos: nulos y duplicados',e:'Los datos reales vienen sucios: vacíos (NaN), repetidos o con formatos raros. isna() encuentra los vacíos, dropna y fillna los quitan o los rellenan, y drop_duplicates quita filas repetidas.',l:'python',x:C`print(df.isna().sum())

df = df.drop_duplicates()
df["precio"] = df["precio"].fillna(df["precio"].median())`,q:'¿Cuándo es mejor rellenar un vacío en vez de borrar la fila entera?'},
 {k:'agg',n:'Agrupar y resumir',e:'groupby agrupa y resume, igual que GROUP BY en SQL.',l:'python',x:C`resumen = df.groupby("categoria")["precio"].agg(["count", "mean", "sum"])
print(resumen.sort_values("sum", ascending=False))`,q:'Escribe la consulta SQL que haría lo mismo que este código.'}
]},
{id:'s5',name:'Visualización',c:'#f2994a',s:'#fdeedd',d:'#a8561a',why:'Convertir números en gráficas que cualquiera entiende.',reto:'Haz 3 gráficas que expliquen algo interesante de tu dataset.',topics:[
 {k:'mpl',n:'Matplotlib básico',e:'Matplotlib dibuja gráficas con Python: plt.plot para líneas y plt.bar para barras. Siempre ponle título y nombre a los ejes.',l:'python',x:C`import matplotlib.pyplot as plt

meses = ["Ene", "Feb", "Mar"]
ventas = [120, 150, 90]

plt.bar(meses, ventas, color="#f6a5c0")
plt.title("Ventas por mes")
plt.ylabel("Unidades")
plt.show()`,q:'¿Por qué una gráfica sin título ni ejes es un problema?'},
 {k:'charts',n:'Barras, líneas y dispersión',e:'Usa barras para comparar categorías, líneas para ver cambios en el tiempo y dispersión para ver si dos variables se relacionan. Evita las tortas con muchas partes.',l:'python',x:C`plt.scatter(df["horas_estudio"], df["nota"])
plt.xlabel("Horas de estudio")
plt.ylabel("Nota")
plt.show()`,q:'Quieres mostrar cómo cambió el precio del dólar durante un año: ¿qué gráfica usas?'},
 {k:'bi',n:'Power BI o Looker Studio',e:'Son herramientas para crear dashboards interactivos casi sin programar: conectas los datos, arrastras gráficas y agregas filtros. Las piden mucho en empleos de analista.',q:'¿Qué ventaja tiene un dashboard frente a una gráfica suelta?'},
 {k:'story',n:'Contar una historia con datos',e:'Un buen análisis responde una pregunta. La estructura es: la pregunta, lo que encontraste, la gráfica que lo demuestra y lo que recomiendas.',q:'Piensa en una pregunta sobre tus propios gastos que podrías responder con datos.'}
]},
{id:'s6',name:'Proyecto de portafolio',c:'#e0a800',s:'#fdf5d6',d:'#7a5c00',why:'La prueba de que sabes hacerlo. Esto es lo que ve un reclutador.',reto:'Explica tu proyecto en 2 minutos a alguien que no sabe nada de datos.',topics:[
 {k:'pick',n:'Elegir un tema que te guste',e:'Escoge algo que te dé curiosidad: videojuegos, fútbol, música o precios en Colombia. Si el tema te interesa, vas a terminar el proyecto. Kaggle y datos.gov.co tienen datasets gratis.',q:'Escribe 3 temas que te darían curiosidad analizar.'},
 {k:'an',n:'Limpiar y analizar los datos',e:'Plantea de 3 a 5 preguntas, limpia los datos con pandas y responde cada pregunta con un número o una gráfica. Ve anotando lo que haces en un notebook.',q:'¿Cómo vas a saber que tu análisis ya está terminado?'},
 {k:'gh',n:'Publicarlo en GitHub con un buen README',e:'El README explica qué pregunta respondiste, qué datos usaste, qué encontraste (con imágenes) y cómo correr el código.',q:'Si un reclutador solo lee tu README durante 30 segundos, ¿qué debe ver primero?'},
 {k:'port',n:'Agregarlo a tu portafolio web',e:'Agrega una tarjeta en tu portafolio con una imagen, un resumen de una línea y el link al repositorio.',q:'¿Qué hace que un proyecto de portafolio destaque frente a un tutorial copiado?'}
]}
];
/* ---- niveles nuevos y ajustes ---- */
R.push(
{id:'s7',name:'Python intermedio',c:'#2fb3b3',s:'#dff6f5',d:'#1a7474',why:'Escribir código más limpio y organizado, como lo hace un programador de verdad.',reto:'Crea una clase Video con título y minutos, y un método que diga si dura más de 10 minutos.',topics:[
 {k:'fstr',n:'f-strings y métodos de texto',e:'Las f-strings meten variables dentro de un texto poniendo una f antes de las comillas. Los textos traen métodos muy útiles: upper, lower, strip (quita espacios), split (lo parte en una lista) y replace.',l:'python',x:C`nombre = "  ana maría  "
limpio = nombre.strip().title()
print(f"Hola, {limpio}. Te faltan {3 * 2} temas")

frase = "python,sql,pandas"
print(frase.split(","))  # ['python', 'sql', 'pandas']`,q:'¿Qué devuelve "  Hola  ".strip().lower()?'},
 {k:'comp',n:'Comprensiones de listas',e:'Son una forma corta de crear una lista a partir de otra en una sola línea. Se leen así: "dame esto, por cada elemento, si cumple esta condición".',l:'python',x:C`numeros = [1, 2, 3, 4, 5, 6]

cuadrados = [n ** 2 for n in numeros]
pares = [n for n in numeros if n % 2 == 0]

print(cuadrados)  # [1, 4, 9, 16, 25, 36]
print(pares)      # [2, 4, 6]`,q:'Reescribe la lista de pares con un for normal y append. ¿Cuál se lee más fácil?'},
 {k:'mod',n:'Módulos e import',e:'Un módulo es un archivo .py con funciones que puedes reutilizar. Python trae muchos incluidos (math, random, datetime) y también puedes crear los tuyos e importarlos.',l:'python',x:C`import random
from math import sqrt

print(random.randint(1, 6))  # un dado
print(sqrt(81))              # 9.0

# desde otro archivo tuyo:
# from mis_utilidades import saludar`,q:'¿Qué diferencia hay entre import math y from math import sqrt?'},
 {k:'date',n:'Fechas con datetime',e:'datetime maneja fechas y horas: la fecha de hoy, cuántos días hay entre dos fechas o cómo convertir un texto en fecha. En análisis de datos casi siempre hay fechas.',l:'python',x:C`from datetime import date, datetime

hoy = date.today()
examen = date(2027, 2, 15)
print((examen - hoy).days, "días para el examen")

fecha = datetime.strptime("20/12/2026", "%d/%m/%Y")
print(fecha.year)`,q:'¿Para qué sirve strptime y qué significa "%d/%m/%Y"?'},
 {k:'poo',n:'Clases y objetos (POO)',e:'Una clase es un molde y los objetos son las cosas que fabricas con ese molde. La clase define atributos (sus datos) y métodos (lo que puede hacer). __init__ se ejecuta cada vez que creas un objeto.',l:'python',x:C`class Tema:
    def __init__(self, nombre, nivel):
        self.nombre = nombre
        self.nivel = nivel
        self.dominado = False

    def dominar(self):
        self.dominado = True
        print(f"¡Dominaste {self.nombre}!")

t = Tema("Variables", 1)
t.dominar()`,q:'¿Qué es self y por qué aparece en cada método?'},
 {k:'lam',n:'lambda y sorted',opt:1,e:'lambda crea funciones pequeñas de una sola línea. Se usa mucho con sorted para ordenar según un criterio.',l:'python',x:C`videos = [("Pandas", 25), ("SQL", 12), ("Git", 8)]
cortos_primero = sorted(videos, key=lambda v: v[1])
print(cortos_primero)`,q:'¿Cómo los ordenarías de mayor a menor duración?'}
]},
{id:'s8',name:'SQL intermedio',c:'#7fae2e',s:'#eef6dc',d:'#4d6b12',why:'Las consultas que separan a alguien que "vio SQL" de alguien que de verdad lo domina.',reto:'Con tu tabla de gastos, saca el gasto más grande de cada categoría usando una función de ventana.',topics:[
 {k:'case',n:'CASE WHEN',e:'Es el if de SQL: crea una columna nueva cuyo valor depende de condiciones.',l:'sql',x:C`SELECT nombre, precio,
  CASE
    WHEN precio > 20000 THEN 'caro'
    WHEN precio > 5000 THEN 'normal'
    ELSE 'barato'
  END AS rango
FROM productos;`,q:'¿Cómo contarías cuántos productos hay en cada rango?'},
 {k:'having',n:'HAVING',e:'WHERE filtra filas antes de agrupar; HAVING filtra los grupos después de GROUP BY. Por eso los totales se filtran con HAVING.',l:'sql',x:C`SELECT categoria, SUM(valor) AS total
FROM gastos
GROUP BY categoria
HAVING SUM(valor) > 100000;`,q:'¿Por qué WHERE SUM(valor) > 100000 da error?'},
 {k:'sub',n:'Subconsultas',e:'Una consulta dentro de otra. Sirve, por ejemplo, para comparar cada fila contra un promedio.',l:'sql',x:C`SELECT nombre, precio
FROM productos
WHERE precio > (SELECT AVG(precio) FROM productos);`,q:'Explica en palabras normales qué devuelve esta consulta.'},
 {k:'cte',n:'CTE con WITH',e:'WITH le pone nombre a una consulta para usarla después como si fuera una tabla. Hace que las consultas largas se lean paso a paso.',l:'sql',x:C`WITH totales AS (
  SELECT categoria, SUM(valor) AS total
  FROM gastos
  GROUP BY categoria
)
SELECT * FROM totales
ORDER BY total DESC;`,q:'¿Qué ventaja tiene usar WITH frente a meter una subconsulta dentro de otra?'},
 {k:'win',n:'Funciones de ventana',e:'Calculan algo sobre un grupo de filas sin juntarlas en una sola fila: rankings, acumulados o comparar con la fila anterior. Las más usadas son ROW_NUMBER, RANK y SUM() OVER.',l:'sql',x:C`SELECT categoria, valor,
  RANK() OVER (PARTITION BY categoria ORDER BY valor DESC) AS puesto
FROM gastos;`,q:'¿Qué diferencia hay entre GROUP BY y PARTITION BY?'},
 {k:'pg',n:'PostgreSQL y DBeaver',h:1,e:'PostgreSQL es una base de datos profesional y gratuita que usan muchas empresas. DBeaver es un programa para conectarte a bases de datos y escribir SQL cómodamente.',q:'¿Qué ventaja tiene PostgreSQL frente a SQLite en una empresa con muchos usuarios?'}
]},
{id:'s9',name:'Estadística para datos',c:'#e8716a',s:'#fde6e4',d:'#a63a33',why:'Sin estadística los números engañan. Esto te ayuda a sacar conclusiones correctas.',reto:'Toma una columna de tu dataset y explica cómo se comporta usando media, mediana y desviación estándar.',topics:[
 {k:'cent',n:'Media, mediana y moda',e:'La media es el promedio. La mediana es el valor del medio cuando ordenas los datos, y no se deja engañar por valores extremos. La moda es el valor que más se repite.',l:'python',x:C`import pandas as pd

sueldos = pd.Series([1.4, 1.5, 1.6, 1.8, 25])  # millones
print(sueldos.mean())    # 6.26 -> engaña
print(sueldos.median())  # 1.6  -> más realista`,q:'Si en un barrio vive un millonario, ¿qué representa mejor el ingreso típico: la media o la mediana?'},
 {k:'disp',n:'Desviación estándar y percentiles',e:'Miden qué tan regados están los datos. La desviación estándar dice cuánto se alejan del promedio en general. Un percentil dice qué valor deja por debajo a cierto porcentaje de los datos.',l:'python',x:C`print(df["precio"].std())
print(df["precio"].quantile([0.25, 0.5, 0.75]))`,q:'Dos cursos tienen promedio 3.5, pero uno tiene desviación 0.2 y el otro 1.5. ¿Qué te dice eso de cada curso?'},
 {k:'dist',n:'Distribuciones y valores atípicos',e:'La distribución es la forma que tienen los datos; la normal tiene forma de campana. Los valores atípicos (outliers) son datos muy alejados del resto: pueden ser errores o casos especiales.',l:'python',x:C`q1, q3 = df["precio"].quantile([0.25, 0.75])
iqr = q3 - q1
atipicos = df[(df["precio"] < q1 - 1.5 * iqr) | (df["precio"] > q3 + 1.5 * iqr)]
print(len(atipicos), "valores atípicos")`,q:'¿Por qué no deberías borrar un valor atípico sin entender de dónde salió?'},
 {k:'corr',n:'Correlación no es causalidad',e:'La correlación mide si dos variables se mueven juntas, en una escala de -1 a 1. Que se muevan juntas no significa que una cause la otra.',l:'python',x:C`print(df["horas_estudio"].corr(df["nota"]))`,q:'Cuando hace calor suben las ventas de helado y también los ahogamientos. ¿El helado causa ahogamientos? ¿Qué está pasando en realidad?'},
 {k:'ab',n:'Pruebas A/B',opt:1,e:'Comparan dos versiones de algo (por ejemplo, dos botones en una página) para saber cuál funciona mejor y si la diferencia es real o fue suerte.',q:'¿Por qué necesitas suficientes personas en cada grupo para confiar en el resultado?'}
]},
{id:'s10',name:'Herramientas del analista',c:'#6b85e8',s:'#e6ebfd',d:'#3348a8',why:'Lo que vas a ver en casi todas las ofertas de trabajo de analista de datos.',reto:'Crea un dashboard en Power BI o Looker Studio con 3 gráficas y al menos un filtro.',topics:[
 {k:'excel',n:'Excel avanzado',h:1,e:'Tablas dinámicas para resumir, BUSCARX para traer datos de otra tabla y SUMAR.SI.CONJUNTO para sumar con condiciones. Muchas empresas todavía trabajan casi todo en Excel.',l:'plaintext',x:C`=BUSCARX(A2; Clientes[Id]; Clientes[Nombre])
=SUMAR.SI.CONJUNTO(Ventas[Valor]; Ventas[Ciudad]; "Bogotá")`,q:'¿Para qué sirve una tabla dinámica?'},
 {k:'pbi',n:'Power BI y DAX básico',h:1,e:'Power BI conecta datos, crea relaciones entre tablas y arma dashboards. DAX es su lenguaje de fórmulas para crear medidas, como totales o porcentajes.',l:'plaintext',x:C`Total ventas = SUM(Ventas[Valor])
Ventas Bogotá = CALCULATE([Total ventas], Ventas[Ciudad] = "Bogotá")`,q:'¿Qué diferencia hay entre una columna calculada y una medida?'},
 {k:'api',n:'APIs con requests',e:'Una API es una puerta para pedirle datos a otro sistema por internet. Con la librería requests haces la petición y recibes la respuesta, casi siempre en JSON.',l:'python',x:C`import requests

r = requests.get("https://api.github.com/users/octocat")
print(r.status_code)  # 200 = todo bien
datos = r.json()
print(datos["public_repos"])`,q:'¿Qué significa el código 200 en una respuesta? ¿Y el 404?'},
 {k:'scrap',n:'Web scraping',opt:1,e:'Es sacar datos de una página web leyendo su HTML, por ejemplo con BeautifulSoup. Revisa siempre que la página lo permita.',l:'python',x:C`from bs4 import BeautifulSoup
import requests

html = requests.get("https://example.com").text
sopa = BeautifulSoup(html, "html.parser")
print(sopa.find("h1").text)`,q:'Si una página tiene API, ¿por qué es mejor usarla en vez de hacer scraping?'},
 {k:'auto',n:'Automatizar reportes',opt:1,e:'Es un script que lee los datos, calcula los números y guarda un Excel o un resumen cada semana, sin que lo hagas a mano.',l:'python',x:C`resumen = df.groupby("categoria")["valor"].sum()
resumen.to_excel("reporte_semanal.xlsx")`,q:'¿Qué tarea repetitiva de tu vida o tu trabajo podrías automatizar con Python?'}
]},
{id:'s11',name:'Machine learning y nube',c:'#c065d6',s:'#f7e6fb',d:'#7f2c94',why:'Para cuando ya seas analista: el camino hacia ciencia de datos e ingeniería de datos.',reto:'Entrena un modelo que prediga un número de tu dataset y explica qué tan bueno es.',topics:[
 {k:'ml',n:'Qué es machine learning',e:'Es enseñarle a un programa a encontrar patrones en los datos para hacer predicciones. En el aprendizaje supervisado aprende con ejemplos que ya traen la respuesta; en el no supervisado busca grupos por su cuenta.',q:'Predecir el precio de una casa, ¿es supervisado o no supervisado? ¿Por qué?'},
 {k:'reg',n:'Regresión lineal con scikit-learn',e:'Predice un número a partir de otros datos. Separas los datos en entrenamiento y prueba para comprobar que el modelo funciona con datos que nunca ha visto.',l:'python',x:C`from sklearn.linear_model import LinearRegression
from sklearn.model_selection import train_test_split

X = df[["horas_estudio"]]
y = df["nota"]
X_tr, X_te, y_tr, y_te = train_test_split(X, y, test_size=0.2)

modelo = LinearRegression().fit(X_tr, y_tr)
print(modelo.score(X_te, y_te))`,q:'¿Por qué no se evalúa el modelo con los mismos datos con los que se entrenó?'},
 {k:'clus',n:'Agrupamiento con K-Means',opt:1,e:'Encuentra grupos de datos parecidos sin que le digas cuáles son; por ejemplo, tipos de clientes según cómo compran.',l:'python',x:C`from sklearn.cluster import KMeans

grupos = KMeans(n_clusters=3, n_init=10).fit_predict(df[["gasto", "visitas"]])
df["grupo"] = grupos`,q:'¿Cómo usaría una tienda estos grupos de clientes?'},
 {k:'etl',n:'ETL y pipelines de datos',e:'ETL significa Extraer, Transformar y Cargar: sacar datos de varias fuentes, limpiarlos y guardarlos donde se van a analizar. Es la base de la ingeniería de datos.',q:'Describe con tus palabras un ETL para las ventas diarias de una tienda.'},
 {k:'bq',n:'Datos en la nube: BigQuery',h:1,opt:1,e:'BigQuery, de Google, guarda y consulta millones de filas con SQL normal, sin instalar nada. Tiene una capa gratuita para practicar.',q:'¿Por qué una empresa guardaría sus datos en la nube en vez de en archivos de Excel?'}
]}
);
{
  const S_=id=>R.find(s=>s.id===id);
  S_('s1').name='Fundamentos de Python';
  S_('s3').name='SQL básico';
  S_('s2').topics.unshift({k:'term',n:'La terminal',h:1,e:'La terminal te deja manejar el computador escribiendo comandos. Al programar la vas a usar todo el tiempo: moverte entre carpetas, correr tus programas e instalar cosas.',l:'bash',x:C`cd Documentos        # entrar a una carpeta
dir                  # ver los archivos (en Mac/Linux: ls)
mkdir mi_proyecto    # crear una carpeta
python main.py       # correr tu programa`,q:'¿Qué comando usarías para entrar a una carpeta y cuál para correr un archivo de Python?'});
  S_('s2').topics.push({k:'jup',n:'VS Code y Jupyter Notebook',h:1,e:'VS Code es el editor donde escribes programas completos. Jupyter (o Google Colab, en el navegador) te deja correr el código por partes y ver resultados y gráficas al instante; es el favorito de los analistas.',q:'¿Cuándo usarías un notebook y cuándo un archivo .py normal?'});
  S_('s2').topics.forEach(t=>{if(t.k==='pip'||t.k==='git')t.h=1});
  S_('s4').topics.unshift({k:'np',n:'NumPy básico',e:'NumPy es la base sobre la que está construido pandas: trabaja con arreglos de números y hace cálculos sobre todos a la vez, sin escribir ciclos.',l:'python',x:C`import numpy as np

precios = np.array([4200, 3800, 2500])
print(precios * 1.19)              # con IVA, todos a la vez
print(precios.mean(), precios.max())`,q:'¿Qué ventaja tiene multiplicar un array de NumPy frente a recorrer una lista con un for?'});
  S_('s4').topics.push({k:'merge',n:'Unir tablas con merge',e:'merge une dos DataFrames usando una columna que tienen en común, igual que JOIN en SQL.',l:'python',x:C`ventas = pd.merge(pedidos, clientes,
                  left_on="cliente_id", right_on="id",
                  how="left")`,q:'¿Qué pasa con los pedidos que no tienen cliente si usas how="inner" en vez de "left"?'},
   {k:'fechas',n:'Fechas en pandas',e:'pd.to_datetime convierte texto en fechas. Después puedes sacar el mes, el año o el día de la semana y agrupar por tiempo.',l:'python',x:C`df["fecha"] = pd.to_datetime(df["fecha"])
df["mes"] = df["fecha"].dt.month
print(df.groupby("mes")["valor"].sum())`,q:'¿Cómo sacarías las ventas por día de la semana?'});
  S_('s5').topics.forEach(t=>{if(t.k==='bi')t.h=1});
  S_('s5').topics.splice(2,0,{k:'sns',n:'Seaborn',h:1,opt:1,e:'Seaborn está construido sobre Matplotlib y hace gráficas estadísticas más bonitas con menos código.',l:'python',x:C`import seaborn as sns

sns.histplot(df["precio"], bins=20)`,q:'¿Qué muestra un histograma?'});
  const ORDER=['s1','s7','s2','s3','s8','s4','s5','s9','s10','s6','s11'];
  R.sort((a,b)=>ORDER.indexOf(a.id)-ORDER.indexOf(b.id));
}
  return R;
})();
