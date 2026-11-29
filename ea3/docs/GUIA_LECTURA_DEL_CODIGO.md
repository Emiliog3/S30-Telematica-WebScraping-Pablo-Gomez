# Guía pedagógica de lectura del código de la Evidencia 3

La finalidad de esta guía es que sea posible **leer el código, comprender lo que significa y explicar para qué sirve** sin limitarse a memorizar comandos. En los tres módulos Python encontrará, junto a las instrucciones importantes, comentarios con las expresiones **«Lectura»** y **«Función»**. En JavaScript se trabaja con comentarios equivalentes por bloque, y en HTML/CSS se documenta la responsabilidad de cada sección. La sangría es la normal y obligatoria de cada lenguaje; modificarla arbitrariamente rompería la ejecución.

## 1. `src/extraccion.py`: de HTML a ocho campos

`import re` se lee «importar el módulo de expresiones regulares, re». Sirve para reconocer números dentro de textos comerciales. `import json` significa «incorporar el lector de datos JSON», necesario para interpretar el bloque que comienza por `script type="application/ld+json"`. `from bs4 import BeautifulSoup` se lee «desde la biblioteca bs4, importar BeautifulSoup»; así Python obtiene las funciones necesarias para recorrer etiquetas HTML.

`def numero_entero(valor):` se lee «definir una función llamada numero_entero que recibe valor». Su papel es transformar una cadena como `1.282 opiniones` en el entero `1282`. `re.search(...)` busca un patrón y `re.sub(...)` reemplaza los separadores de miles. `if coincidencia is None:` se lee «si no se encontró coincidencia»; en ese caso devuelve cero, y una validación posterior advierte que no hay dato suficiente.

`def extraer_producto(html):` se lee «definir la función que recibe un documento HTML y construye su ficha». La línea `pagina = BeautifulSoup(html, "html.parser")` se lee «guardar en pagina el resultado de analizar html con el intérprete HTML incorporado». `for etiqueta in pagina.select(...):` significa «por cada etiqueta encontrada con ese selector». `try/except` intenta interpretar JSON y captura un formato incorrecto sin ocultar que la entrada era inválida. La instrucción `return {...}` entrega un diccionario con los mismos **ocho campos** usados en las evidencias previas.

`def validar_producto(registro):` se lee «definir una función de comprobación que recibe el registro». Las condiciones `if` evalúan moneda, calificación, presencia de datos y cantidades. `raise ValueError(...)` se lee «generar un error de valor con el mensaje indicado»; evita producir una web aparentemente correcta cuando los datos de entrada son incorrectos.

## 2. `src/analisis.py`: cómo se relacionan las mediciones

`with Path(ruta).open(...) as archivo:` se lee «abrir temporalmente la ruta como archivo»; el bloque se cierra automáticamente. `csv.DictReader(archivo)` interpreta cada fila con los nombres de las columnas como claves de un diccionario. `if not columnas.issubset(...):` pregunta si falta alguna columna exigida; de ser así, el programa se detiene, sin inventar valores.

`for fila in filas:` significa «recorrer las filas de la tabla una a una». `float(...)` convierte cada medición a número decimal. Las comparaciones aseguran que la completitud esté entre 0 y 100 y que el tiempo sea no negativo. `sorted(..., key=lambda fila: ...)` se lee «ordenar las filas según el lugar que ocupa el nombre de su método en la lista establecida». Sirve para mostrar BeautifulSoup, Selenium y Scrapy siempre en el mismo orden, independientemente del orden del archivo CSV.

`def crear_modelo(ruta_html, ruta_metricas):` combina ficha, mediciones y procedencia. La salida incluye `fecha_corte`, `origen`, `url_producto` y `tipo_dato`, porque en analítica de datos es tan importante explicar **de dónde procede** una cifra como mostrar su valor.

## 3. `src/construccion.py`: cómo se construye la aplicación

`RAIZ = Path(__file__).resolve().parents[1]` identifica la raíz `ea3` aunque la terminal esté abierta en otra ubicación. `def construir_sitio(...):` reúne la construcción de todos los archivos. El bloque `mkdir(parents=True, exist_ok=True)` se lee «crear el directorio, incluyendo sus carpetas superiores, si todavía no existe».

`for nombre in (...)` recorre los recursos de la web; `shutil.copy2(...)` los copia a `dist/assets`. `json.dumps(...)` transforma un diccionario de Python en texto JSON. La secuencia de reemplazos `replace(...)` inserta los datos comprobados en la plantilla HTML, y `html.escape(...)` protege los nombres y títulos para que se interpreten como texto, no como etiquetas.

`csv.DictWriter(...)` construye una tabla con nombres de columnas. `writeheader()` escribe el encabezado; `writerows(...)` agrega las filas. El resultado son dos CSV descargables y un JSON completo. `.nojekyll` indica que GitHub Pages debe servir directamente los recursos generados.

La condición `if __name__ == "__main__":` se lee «si Python está ejecutando directamente este archivo». Su importancia es permitir usar las funciones desde pruebas unitarias sin que la aplicación se vuelva a construir por accidente.

## 4. `web/app.js`: la parte interactiva

`const datos = window.EA3_DATOS;` se lee «declarar una constante llamada datos que contiene el modelo insertado en la página». El navegador no necesita descargar nuevos datos comerciales. `new Intl.NumberFormat('es-CO', ...)` forma números para mostrar separadores en Colombia.

`function dibujarGrafico(metrica) { ... }` define una función que recibe el indicador elegido. `map(...)` recupera la lista de tiempos cuando se necesita establecer la escala. `forEach(...)` recorre las mediciones para crear las tres barras; `document.createElement(...)` incorpora cada elemento y `textContent` escribe textos sin convertirlos en HTML ejecutable. `setAttribute('aria-label', ...)` facilita que los lectores de pantalla interpreten el gráfico.

`addEventListener('click', ...)` se lee «escuchar el clic del usuario». Se usa para cambiar entre completitud y tiempo. `addEventListener('input', actualizarSimulacion)` escucha el movimiento de la barra de descuento. `Math.round(...)` redondea el cálculo a pesos enteros. La fórmula `base * (1 - porcentaje / 100)` es una simulación matemática, no modifica la ficha de origen.

## 5. `web/index.template.html` y `web/styles.css`

El HTML establece la **estructura semántica**: `<header>` identifica la cabecera, `<main>` el contenido central, `<section>` los apartados, `<article>` las tarjetas y `<footer>` los créditos. Los identificadores (`id`) son puntos de conexión que utiliza JavaScript. Los enlaces a `datos/*.csv` y `datos/*.json` permiten descargar resultados originales.

Las reglas de CSS definen **presentación**, no procesamiento. `display: grid` organiza tarjetas y barras, `@media(max-width:680px)` adapta columnas a móviles y `:focus-visible` muestra el foco de teclado. `prefers-reduced-motion` reduce transiciones para quienes lo solicitan. Los nombres de clases se agrupan por componente para facilitar el mantenimiento.

## 6. `tests/test_ea3.py`: interpretación de las pruebas

`class PruebasEvidencia3(unittest.TestCase):` se lee «crear una clase de pruebas que hereda del mecanismo de unittest». Cada método llamado `test_...` representa una condición verificable: ocho campos, marca/modelo, precio, moneda, calificación, ventas, calidad de las métricas, generación de recursos y trazabilidad. `self.assertEqual(...)` exige igualdad; `self.assertTrue(...)` exige que una condición sea verdadera; `with self.assertRaises(ValueError):` comprueba que una entrada inválida se rechace correctamente.

`tempfile.TemporaryDirectory()` crea una carpeta que desaparece al terminar la prueba, de manera que la verificación no deja archivos innecesarios ni cambia el proyecto. Al final, el comando `python -m unittest discover -s tests -v` debe informar que **24 pruebas se ejecutaron y aprobaron**.

## 7. `.github/workflows/ea3-ci-cd.yml`: qué ejecuta GitHub

`on` declara qué eventos inician el proceso; `jobs` agrupa los trabajos y `steps` las instrucciones. `uses` llama a una acción preparada por GitHub, mientras `run` ejecuta literalmente un comando. `needs: calidad` exige que una etapa anterior termine correctamente. La condición `if` impide publicar código no integrado en `main`. En este archivo la sangría es jerárquica y sigue las convenciones del lenguaje YAML.

Para explicar cada campo del YAML, incluida la diferencia entre **pruebas**, **artefactos** y **despliegue**, se recomienda leer [`AUTOMATIZACION_PASO_A_PASO.md`](AUTOMATIZACION_PASO_A_PASO.md).

## 8. Cómo estudiar el proyecto en Visual Studio Code

Primero abra el notebook y ejecute cada celda. Luego revise `src/extraccion.py` para comprender la obtención de datos; continúe por `src/analisis.py`, donde se revisan los resultados; después lea `src/construccion.py`, que prepara la web. Finalmente, ejecute las pruebas y abra el resultado `dist/index.html`. Solo después de comprobar lo local conviene leer y ejecutar el workflow en GitHub. Este orden permite reconocer el propósito de cada línea sin perder de vista el problema académico que estamos resolviendo.
