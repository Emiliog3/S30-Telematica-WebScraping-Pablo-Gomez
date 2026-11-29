"""Genera una aplicación web estática, interactiva y reproducible.

La salida puede abrirse sin conexión y también publicarse en GitHub Pages.
No se usa una API privada ni un servicio externo para ejecutar el análisis.
"""

# Lectura: argparse permite aceptar opciones cuando abrimos la terminal.
# Función: las rutas se configuran sin necesidad de modificar el archivo.
import argparse

# Lectura: usamos csv para escribir resultados en un formato tabular.
# Función: los archivos exportados pueden abrirse en Excel o Python.
import csv

# Lectura: importamos json para generar el contenido estructurado de la web.
# Función: JavaScript puede trabajar con los datos sin llamar a un servidor.
import json

# Lectura: usamos shutil para trasladar las hojas de estilo y los scripts.
# Función: la carpeta de publicación conserva todos los recursos requeridos.
import shutil

# Lectura: incorporamos Path para tratar las ubicaciones del proyecto.
# Función: el mismo comando funciona desde Windows y GitHub Actions.
from pathlib import Path

# Lectura: importamos escape para tratar nombres y títulos como texto seguro.
# Función: evita insertar etiquetas HTML no deseadas desde un dato comercial.
from html import escape

# Lectura: importamos la función que construye el modelo de análisis.
# Función: extraemos y validamos antes de producir cualquier archivo de salida.
from .analisis import crear_modelo

# Lectura: situamos la raíz del módulo junto a su carpeta superior.
# Función: los valores predeterminados no dependen del directorio de la terminal.
RAIZ = Path(__file__).resolve().parents[1]


def escribir_csv(ruta, filas, columnas):
    """Escribe filas ordenadas sin añadir campos imprevistos."""
    # Lectura: abrimos el archivo de salida con UTF-8 compatible con Excel.
    # Función: evitamos problemas con las tildes y los separadores de línea.
    with ruta.open("w", encoding="utf-8-sig", newline="") as archivo:
        escritor = csv.DictWriter(archivo, fieldnames=columnas)
        escritor.writeheader()
        escritor.writerows(filas)


def construir_sitio(ruta_html=None, ruta_metricas=None, salida=None):
    """Valida los datos, genera la interfaz y comprueba los archivos esenciales."""
    # Lectura: cuando no indicamos archivos, elegimos los datos académicos del proyecto.
    # Función: facilita ejecutar el comando desde cualquier carpeta.
    ruta_html = Path(ruta_html) if ruta_html else RAIZ / "datos" / "snapshot_ea1.html"
    ruta_metricas = Path(ruta_metricas) if ruta_metricas else RAIZ / "datos" / "metricas_ea1.csv"
    salida = Path(salida) if salida else RAIZ / "dist"

    # Lectura: obtenemos el modelo único y comprobado por las funciones de análisis.
    # Función: el HTML, JSON y CSV siempre describen exactamente las mismas cifras.
    modelo = crear_modelo(ruta_html, ruta_metricas)
    producto = modelo["producto"]

    # Lectura: creamos las carpetas para la web y sus descargas.
    # Función: GitHub Pages recibirá un directorio listo para publicar.
    (salida / "assets").mkdir(parents=True, exist_ok=True)
    (salida / "datos").mkdir(parents=True, exist_ok=True)

    # Lectura: copiamos tres recursos locales de la interfaz.
    # Función: la aplicación funciona sin depender de bibliotecas JavaScript externas.
    for nombre in ("styles.css", "app.js", "marca.svg"):
        shutil.copy2(RAIZ / "web" / nombre, salida / "assets" / nombre)

    # Lectura: convertimos el diccionario de datos a JSON legible y bien indentado.
    # Función: quienes auditen la evidencia podrán comprobar su contenido fácilmente.
    (salida / "datos" / "registro.json").write_text(
        json.dumps(modelo, ensure_ascii=False, indent=2) + "\n", encoding="utf-8"
    )

    # Lectura: escribimos las mediciones de las tres herramientas en un CSV.
    # Función: conserva el dato original con el que se construyen los gráficos.
    escribir_csv(salida / "datos" / "metricas.csv", modelo["metricas"],
                 ["metodo", "fuente", "completitud_pct", "segundos"])

    # Lectura: guardamos una tabla independiente con los atributos del router.
    # Función: ofrece una segunda forma de comprobar y reutilizar la información.
    escribir_csv(salida / "datos" / "producto.csv", [producto], list(producto))

    # Lectura: leemos una plantilla HTML que mantiene separado diseño y procesamiento.
    # Función: cambiar colores o textos no obliga a tocar las reglas de extracción.
    plantilla = (RAIZ / "web" / "index.template.html").read_text(encoding="utf-8")

    # Lectura: escapamos tres caracteres peligrosos dentro del JSON de JavaScript.
    # Función: los datos no pueden cerrar el bloque script ni alterar la página.
    datos_js = json.dumps(modelo, ensure_ascii=False, separators=(",", ":"))
    datos_js = datos_js.replace("<", "\\u003c").replace(">", "\\u003e").replace("&", "\\u0026")

    # Lectura: sustituimos los marcadores de la plantilla por los valores estudiados.
    # Función: el contenido principal también se ve cuando JavaScript está desactivado.
    html = (plantilla.replace("__DATOS_EA3__", datos_js)
                    .replace("__PRODUCTO__", escape(producto["titulo"]))
                    .replace("__PRECIO__", f"{producto['precio_cop']:,}".replace(",", "."))
                    .replace("__CALIFICACION__", f"{producto['calificacion']:.1f}".replace(".", ","))
                    .replace("__OPINIONES__", f"{producto['opiniones']:,}".replace(",", "."))
                    .replace("__VENTAS__", f"{producto['ventas_minimas']:,}".replace(",", ".")))

    # Lectura: escribimos el archivo inicial de la aplicación web.
    # Función: GitHub Pages siempre necesita una página principal llamada index.html.
    (salida / "index.html").write_text(html, encoding="utf-8")

    # Lectura: creamos el archivo vacío que evita el procesamiento Jekyll.
    # Función: GitHub Pages conservará los recursos exactamente como se generaron.
    (salida / ".nojekyll").touch()

    # Lectura: verificamos la existencia y el tamaño de todos los productos relevantes.
    # Función: un archivo incompleto impide considerar satisfactoria la construcción.
    exigidos = ["index.html", "assets/styles.css", "assets/app.js", "assets/marca.svg",
                "datos/registro.json", "datos/metricas.csv", "datos/producto.csv"]
    for archivo in exigidos:
        if not (salida / archivo).is_file() or (salida / archivo).stat().st_size == 0:
            raise RuntimeError(f"La construcción no generó correctamente {archivo}.")

    # Lectura: retornamos la ruta junto con el modelo que la originó.
    # Función: las pruebas pueden inspeccionar el resultado sin ejecutar comandos externos.
    return salida, modelo


def main():
    """Punto de entrada de la construcción web para VS Code y GitHub Actions."""
    # Lectura: definimos el programa de consola y tres rutas configurables.
    # Función: mantenemos el comando comprensible y documentado.
    parser = argparse.ArgumentParser(description="Construir la aplicación web académica de la EA3.")
    parser.add_argument("--html", type=Path, default=None, help="Copia académica HTML de la EA1.")
    parser.add_argument("--metricas", type=Path, default=None, help="Tabla de mediciones históricas de la EA1.")
    parser.add_argument("--salida", type=Path, default=None, help="Directorio que se publicará en la nube.")

    # Lectura: parse_args interpreta lo que escribimos después del nombre del programa.
    # Función: cada valor se entrega a la construcción en la opción adecuada.
    argumentos = parser.parse_args()
    destino, modelo = construir_sitio(argumentos.html, argumentos.metricas, argumentos.salida)

    # Lectura: el programa muestra un mensaje explícito de éxito local.
    # Función: el estudiante sabe qué se verificó y dónde abrir el index.html.
    print(f"EA3 local: {len(modelo['producto'])}/8 campos y {len(modelo['metricas'])} métodos.")
    print(f"Sitio generado en: {destino.resolve()}")
    print("La publicación pública solo se confirma después de ejecutar GitHub Actions.")


# Lectura: comprobamos si este módulo se abrió directamente como programa.
# Función: al importarlo para pruebas unitarias no se construye el sitio por sorpresa.
if __name__ == "__main__":
    main()
