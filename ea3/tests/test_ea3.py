"""Verificaciones reproducibles del procesamiento, la web y la trazabilidad."""

# Lectura: importamos herramientas de pruebas, rutas y archivos temporales.
# Función: validamos sin modificar ni ensuciar los archivos originales del proyecto.
import json
import tempfile
import unittest
from pathlib import Path

# Lectura: añadimos la raíz de EA3 al camino desde el que se cargan los módulos.
# Función: las pruebas funcionan en VS Code y en los ejecutores de GitHub Actions.
import sys
RAIZ = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(RAIZ))

# Lectura: importamos exclusivamente las funciones que vamos a comprobar.
# Función: cada prueba revisa una responsabilidad concreta del programa.
from src.extraccion import CAMPOS, FECHA_CORTE, decimal_seguro, extraer_producto, numero_entero, validar_producto
from src.analisis import crear_modelo, leer_metricas
from src.construccion import construir_sitio


class PruebasEvidencia3(unittest.TestCase):
    """Revisa la continuidad del caso y los productos que publicará Pages."""

    # Lectura: setUpClass se ejecuta una única vez antes de los casos de prueba.
    # Función: todos parten de los mismos archivos históricos de referencia.
    @classmethod
    def setUpClass(cls):
        cls.html = (RAIZ / "datos" / "snapshot_ea1.html").read_text(encoding="utf-8")
        cls.registro = extraer_producto(cls.html)
        cls.ruta_metricas = RAIZ / "datos" / "metricas_ea1.csv"

    def test_01_ocho_campos_obligatorios(self):
        """Comprueba que el modelo no haya perdido atributos de la EA1."""
        self.assertEqual(len(CAMPOS), 8)
        self.assertEqual(set(self.registro), set(CAMPOS))

    def test_02_producto_historico(self):
        """Verifica que seguimos trabajando exactamente con el mismo router."""
        self.assertEqual(self.registro["modelo"], "Archer C64")
        self.assertEqual(self.registro["marca"], "TP-Link")

    def test_03_precio_moneda(self):
        """Evita presentar importes distintos como la observación original."""
        self.assertEqual(self.registro["precio_cop"], 112285)
        self.assertEqual(self.registro["moneda"], "COP")

    def test_04_reputacion_y_opiniones(self):
        """Conserva la calificación y el conteo reportados en la muestra."""
        self.assertEqual(self.registro["opiniones"], 1282)
        self.assertAlmostEqual(self.registro["calificacion"], 4.8)

    def test_05_ventas_minimas(self):
        """El número de ventas es un límite inferior, no el total exacto."""
        self.assertEqual(self.registro["ventas_minimas"], 1000)

    def test_06_normalizacion_textos(self):
        """Comprueba dos formatos reales encontrados durante el scraping."""
        self.assertEqual(numero_entero("1.282 opiniones"), 1282)
        self.assertEqual(numero_entero("+1000 vendidos"), 1000)

    def test_07_entero_no_disponible(self):
        """Una cifra no disponible debe rechazarse al validar, no inventarse."""
        self.assertEqual(numero_entero("no disponible"), 0)
        self.assertEqual(numero_entero(None), 0)

    def test_08_decimal_invalido(self):
        """Comprueba que el programa avise si una cifra no es interpretable."""
        with self.assertRaises(ValueError):
            decimal_seguro("precio oculto")

    def test_09_html_sin_producto(self):
        """Un HTML cualquiera no puede presentarse como la ficha del router."""
        with self.assertRaises(ValueError):
            extraer_producto("<html><body>Sin producto</body></html>")

    def test_10_json_ld_incorrecto(self):
        """La página no debe crear registros cuando el JSON-LD es incorrecto."""
        with self.assertRaises(ValueError):
            extraer_producto('<script type="application/ld+json">{mal}</script>')

    def test_11_validacion_completa(self):
        """Comprueba las reglas establecidas antes de cualquier despliegue."""
        self.assertTrue(validar_producto(self.registro))

    def test_12_rechazo_moneda(self):
        """Una moneda distinta de COP invalida la ficha del ejercicio."""
        with self.assertRaisesRegex(ValueError, "COP"):
            validar_producto({**self.registro, "moneda": "USD"})

    def test_13_rechazo_precio(self):
        """El sistema no permite precios cero o negativos."""
        with self.assertRaises(ValueError):
            validar_producto({**self.registro, "precio_cop": -1})

    def test_14_rechazo_calificacion(self):
        """La reputación comercial debe quedar dentro de la escala conocida."""
        with self.assertRaises(ValueError):
            validar_producto({**self.registro, "calificacion": 5.8})

    def test_15_rechazo_campo_faltante(self):
        """Las variables obligatorias deben estar presentes y tener contenido."""
        with self.assertRaises(ValueError):
            validar_producto({**self.registro, "titulo": ""})

    def test_16_lectura_tres_metodos(self):
        """Evita que el informe pierda una de las herramientas comparadas."""
        filas = leer_metricas(self.ruta_metricas)
        self.assertEqual([fila["metodo"] for fila in filas], ["BeautifulSoup", "Selenium", "Scrapy"])

    def test_17_completitud_documentada(self):
        """No modifica los porcentajes de la ejecución histórica."""
        filas = leer_metricas(self.ruta_metricas)
        self.assertEqual([fila["completitud_pct"] for fila in filas], [100, 100, 87.5])

    def test_18_rechazo_otra_fuente(self):
        """Prohíbe sustituir el respaldo por una extracción supuestamente actual."""
        with tempfile.TemporaryDirectory() as directorio:
            ruta = Path(directorio) / "metricas.csv"
            texto = self.ruta_metricas.read_text(encoding="utf-8")
            ruta.write_text(texto.replace("snapshot_academico", "extraccion_en_vivo"), encoding="utf-8")
            with self.assertRaises(ValueError):
                leer_metricas(ruta)

    def test_19_rechazo_metricas_fuera_escala(self):
        """Los porcentajes superiores a cien no pueden aprobarse."""
        with tempfile.TemporaryDirectory() as directorio:
            ruta = Path(directorio) / "metricas.csv"
            texto = self.ruta_metricas.read_text(encoding="utf-8")
            ruta.write_text(texto.replace("87.5", "1000"), encoding="utf-8")
            with self.assertRaises(ValueError):
                leer_metricas(ruta)

    def test_20_modelo_con_trazabilidad(self):
        """El origen y la fecha histórica siguen asociados al registro."""
        modelo = crear_modelo(RAIZ / "datos" / "snapshot_ea1.html", self.ruta_metricas)
        self.assertEqual(modelo["procedencia"]["fecha_corte"], FECHA_CORTE)
        self.assertEqual(modelo["procedencia"]["tipo_dato"], "histórico_académico_no_actual")

    def test_21_generacion_siete_archivos(self):
        """El directorio publicado debe contener todo lo que usa la web."""
        with tempfile.TemporaryDirectory() as directorio:
            destino, _ = construir_sitio(salida=Path(directorio) / "dist")
            rutas = ["index.html", "assets/styles.css", "assets/app.js", "assets/marca.svg",
                     "datos/registro.json", "datos/metricas.csv", "datos/producto.csv"]
            self.assertTrue(all((destino / ruta).stat().st_size > 0 for ruta in rutas))

    def test_22_json_consistente(self):
        """Los formatos de salida tienen que reflejar el dato procesado."""
        with tempfile.TemporaryDirectory() as directorio:
            destino, modelo = construir_sitio(salida=Path(directorio) / "dist")
            escrito = json.loads((destino / "datos/registro.json").read_text(encoding="utf-8"))
            self.assertEqual(escrito, modelo)

    def test_23_html_con_advertencia(self):
        """El sitio nunca debe presentar los valores como precios de hoy."""
        with tempfile.TemporaryDirectory() as directorio:
            destino, _ = construir_sitio(salida=Path(directorio) / "dist")
            html = (destino / "index.html").read_text(encoding="utf-8")
            self.assertIn("no cotización actual", html)
            self.assertIn("2026", html)

    def test_24_html_sin_marcadores_pendientes(self):
        """El HTML compilado debe ser autónomo y contener su modelo."""
        with tempfile.TemporaryDirectory() as directorio:
            destino, _ = construir_sitio(salida=Path(directorio) / "dist")
            html = (destino / "index.html").read_text(encoding="utf-8")
            self.assertNotIn("__DATOS_EA3__", html)
            self.assertNotIn("__PRECIO__", html)
            self.assertIn("window.EA3_DATOS", html)


# Lectura: si abrimos este archivo directamente, ejecutamos las pruebas.
# Función: permite diagnosticarlo manualmente sin depender de otra herramienta.
if __name__ == "__main__":
    unittest.main(verbosity=2)
