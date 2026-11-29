"""Comprueba las métricas históricas y prepara los datos que consumirá la aplicación."""

# Lectura: importamos csv, la biblioteca de lectura y escritura de tablas.
# Función: recupera las métricas realmente documentadas en la primera evidencia.
import csv

# Lectura: importamos Path para tratar las rutas de forma portable.
# Función: el código sirve en Windows, Linux y los ejecutores de GitHub Actions.
from pathlib import Path

# Lectura: reutilizamos el extractor y la validación que acompañan este proyecto.
# Función: centraliza las reglas de calidad en un único lugar.
from .extraccion import FECHA_CORTE, URL_PRODUCTO, extraer_producto, validar_producto

# Lectura: fijamos los nombres de los métodos observados en la EA1.
# Función: un método no medido no debe introducirse accidentalmente al informe.
METODOS = ("BeautifulSoup", "Selenium", "Scrapy")


def leer_metricas(ruta):
    """Revisa columnas, métodos, origen y rangos de las cifras comparativas."""
    # Lectura: abrimos el CSV con UTF-8 y con soporte para la marca BOM.
    # Función: se procesan correctamente los CSV preparados desde Excel.
    with Path(ruta).open(encoding="utf-8-sig", newline="") as archivo:
        lector = csv.DictReader(archivo)
        columnas = {"metodo", "fuente", "completitud_pct", "segundos"}
        if not columnas.issubset(lector.fieldnames or []):
            raise ValueError("La tabla de métricas no tiene las cuatro columnas exigidas.")
        filas = list(lector)

    # Lectura: verificamos que existan exactamente tres métodos distintos.
    # Función: el tablero no puede presentar una comparación parcial como si fuera íntegra.
    if len(filas) != 3 or {fila["metodo"] for fila in filas} != set(METODOS):
        raise ValueError("Se esperan las tres mediciones de BeautifulSoup, Selenium y Scrapy.")

    # Lectura: recorremos las observaciones y convertimos sus cifras.
    # Función: las validaciones impiden publicarlas cuando están fuera de escala.
    resultado = []
    for fila in filas:
        try:
            completitud = float(fila["completitud_pct"])
            segundos = float(fila["segundos"])
        except (TypeError, ValueError):
            raise ValueError("Las métricas de completitud y tiempo deben ser numéricas.") from None
        if not (0 <= completitud <= 100 and 0 <= segundos < 3600):
            raise ValueError("Las métricas están por fuera de los rangos admitidos.")
        if fila["fuente"] != "snapshot_academico":
            raise ValueError("Las mediciones deben declarar su fuente académica histórica.")
        resultado.append({"metodo": fila["metodo"], "fuente": fila["fuente"],
                          "completitud_pct": completitud, "segundos": segundos})

    # Lectura: ordenamos las mediciones según el método, sin alterar los valores.
    # Función: la comparación conserva un orden común en gráficos y descargas.
    return sorted(resultado, key=lambda fila: METODOS.index(fila["metodo"]))


def crear_modelo(ruta_html, ruta_metricas):
    """Construye un único modelo trazable para la web y sus archivos descargables."""
    # Lectura: leemos el HTML como texto en UTF-8.
    # Función: el análisis depende de una fuente local que siempre puede recuperarse.
    html = Path(ruta_html).read_text(encoding="utf-8")

    # Lectura: aplicamos el extractor y comprobamos las reglas de calidad.
    # Función: se detiene el despliegue si falta información esencial del producto.
    producto = extraer_producto(html)
    validar_producto(producto)

    # Lectura: incorporamos al mismo modelo la comparación de herramientas.
    # Función: el sitio conserva la continuidad de la EA1 y la EA2.
    metricas = leer_metricas(ruta_metricas)

    # Lectura: devolvemos un diccionario con los datos y sus metadatos.
    # Función: la procedencia y la fecha quedan visibles en cada formato de salida.
    return {
        "producto": producto,
        "metricas": metricas,
        "procedencia": {
            "fecha_corte": FECHA_CORTE,
            "origen": "snapshot_academico_EA1_reutilizado_en_EA2_y_EA3",
            "url_producto": URL_PRODUCTO,
            "tipo_dato": "histórico_académico_no_actual",
            "fecha_medicion": "2026-10-26",
            "aclaracion": "La aplicación no consulta precios de Mercado Libre en tiempo real.",
        },
    }
