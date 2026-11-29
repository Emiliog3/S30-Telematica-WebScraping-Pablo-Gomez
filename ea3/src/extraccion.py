"""Recupera los datos históricos que ya se analizaron en las evidencias 1 y 2.

Este módulo NO solicita información a Mercado Libre en tiempo real. Conserva el
mismo HTML académico usado en la EA2 para asegurar continuidad y trazabilidad.
"""

# Lectura: importamos el módulo de expresiones regulares, conocido como «re».
# Función: sirve para reconocer números y palabras dentro de los textos del HTML.
import re

# Lectura: incorporamos el módulo estándar de Python que trabaja con archivos JSON.
# Función: interpreta los datos estructurados JSON-LD publicados en la muestra.
import json

# Lectura: de la biblioteca decimal tomamos Decimal e InvalidOperation.
# Función: evitamos errores innecesarios de precisión al interpretar cantidades.
from decimal import Decimal, InvalidOperation

# Lectura: desde bs4 importamos la clase BeautifulSoup.
# Función: convierte el HTML en una estructura que se puede consultar por etiquetas.
from bs4 import BeautifulSoup

# Lectura: esta tupla fija los ocho atributos obligatorios del producto.
# Función: mantiene el mismo modelo de datos de las actividades anteriores.
CAMPOS = ("titulo", "marca", "modelo", "precio_cop", "moneda", "calificacion", "opiniones", "ventas_minimas")

# Lectura: asignamos a FECHA_CORTE el día documentado en el ejercicio inicial.
# Función: advierte que los precios y las métricas son históricos, no actuales.
FECHA_CORTE = "2026-10-25"

# Lectura: guardamos la dirección pública del artículo analizado inicialmente.
# Función: quien revise la evidencia podrá identificar su procedencia comercial.
URL_PRODUCTO = "https://www.mercadolibre.com.co/tp-link-router-wifi-dual-band-gigabit-ac1200-archer-c64/p/MCO19592151"


def numero_entero(valor):
    """Lee el primer entero escrito como '1.282 opiniones' o '+1000 vendidos'."""
    # Lectura: si recibimos un valor vacío, devolvemos cero.
    # Función: la validación posterior rechazará los datos que no se encontraron.
    if valor is None:
        return 0

    # Lectura: buscamos la primera secuencia de dígitos, puntos o comas.
    # Función: aislamos las cifras de palabras como «opiniones» o «vendidos».
    coincidencia = re.search(r"\d[\d.,]*", str(valor))

    # Lectura: cuando la búsqueda no encuentra una cifra, regresamos cero.
    # Función: la ausencia del dato se declara y no se reemplaza con una cifra inventada.
    if coincidencia is None:
        return 0

    # Lectura: eliminamos puntos y comas del número que encontramos.
    # Función: los conteos como «1.282» quedan convertidos a 1282.
    numero_limpio = re.sub(r"[.,]", "", coincidencia.group())
    return int(numero_limpio)


def decimal_seguro(valor):
    """Convierte un dato numérico sin ocultar problemas de formato."""
    # Lectura: pasamos el dato a una representación decimal explícita.
    # Función: evitamos inferencias silenciosas sobre cifras monetarias.
    try:
        return Decimal(str(valor).strip())
    except (InvalidOperation, ValueError):
        raise ValueError(f"La cifra «{valor}» no tiene un formato numérico válido.") from None


def extraer_producto(html):
    """Interpreta el JSON-LD Product y recupera el indicador mínimo de ventas."""
    # Lectura: BeautifulSoup analiza el HTML utilizando el parser de Python.
    # Función: permite inspeccionar una copia académica sin navegar por Internet.
    pagina = BeautifulSoup(html, "html.parser")

    # Lectura: recorremos todos los bloques que se declaran como JSON-LD.
    # Función: no suponemos que el primer script del documento contenga el producto.
    for etiqueta in pagina.select('script[type="application/ld+json"]'):
        if not etiqueta.string:
            continue

        # Lectura: intentamos transformar el texto del script en datos JSON.
        # Función: un bloque incorrecto no debe detener la búsqueda del producto.
        try:
            entidades = json.loads(etiqueta.string)
        except json.JSONDecodeError:
            continue

        # Lectura: convertimos una entidad individual en una lista de candidatos.
        # Función: el recorrido funciona tanto con un objeto como con una lista JSON-LD.
        candidatos = entidades if isinstance(entidades, list) else [entidades]
        for producto in candidatos:
            if not isinstance(producto, dict):
                continue

            # Lectura: consultamos el atributo especial «arroba type» del candidato.
            # Función: descartamos entidades que no sean una ficha de producto.
            tipos = producto.get("@type", "")
            tipos = tipos if isinstance(tipos, list) else [tipos]
            if "Product" not in tipos:
                continue

            # Lectura: obtenemos tres grupos de información de la ficha elegida.
            # Función: separamos oferta, marca y reputación para analizarlos con cuidado.
            oferta = producto.get("offers", {})
            marca = producto.get("brand", {})
            reputacion = producto.get("aggregateRating", {})
            oferta = oferta[0] if isinstance(oferta, list) and oferta else oferta
            oferta = oferta if isinstance(oferta, dict) else {}
            marca = marca.get("name", "") if isinstance(marca, dict) else marca
            reputacion = reputacion if isinstance(reputacion, dict) else {}

            # Lectura: localizamos el subtítulo comercial que contiene las ventas.
            # Función: el número de ventas viene del contenido visible y no del JSON-LD.
            subtitulo = pagina.select_one(".ui-pdp-subtitle")
            texto_ventas = subtitulo.get_text(" ", strip=True) if subtitulo else ""
            ventas = re.search(r"([\d.,]+)\s*vendidos", texto_ventas, flags=re.I)

            # Lectura: devolvemos un diccionario con las ocho variables acordadas.
            # Función: el resultado conserva la estructura utilizada desde la EA1.
            return {
                "titulo": str(producto.get("name", "")).strip(),
                "marca": str(marca).strip(),
                "modelo": str(producto.get("model", "")).strip(),
                "precio_cop": int(decimal_seguro(oferta.get("price", ""))),
                "moneda": str(oferta.get("priceCurrency", "")).strip(),
                "calificacion": float(decimal_seguro(reputacion.get("ratingValue", ""))),
                "opiniones": numero_entero(reputacion.get("reviewCount")),
                "ventas_minimas": numero_entero(ventas.group(1)) if ventas else 0,
            }

    # Lectura: emitimos un error claro si el HTML no contiene una ficha Product.
    # Función: evitamos fabricar un registro cuando la fuente no tiene datos suficientes.
    raise ValueError("El archivo HTML no contiene una ficha JSON-LD Product utilizable.")


def validar_producto(registro):
    """Comprueba completitud y coherencia antes de publicar el registro."""
    # Lectura: elaboramos una lista de campos obligatorios sin contenido.
    # Función: así podemos informar exactamente qué dato falta.
    faltantes = [campo for campo in CAMPOS if registro.get(campo) in (None, "", 0)]
    if faltantes:
        raise ValueError("Faltan datos obligatorios: " + ", ".join(faltantes))

    # Lectura: comparamos la moneda con el código internacional COP.
    # Función: impedimos mostrar una cantidad de otra moneda como pesos colombianos.
    if registro["moneda"] != "COP":
        raise ValueError("El precio debe estar expresado en pesos colombianos (COP).")

    # Lectura: comprobamos que la calificación esté entre cero y cinco.
    # Función: se rechazan valores que no tendrían sentido en esta escala.
    if not 0 <= registro["calificacion"] <= 5:
        raise ValueError("La calificación está por fuera de la escala 0 a 5.")

    # Lectura: exigimos que los conteos y el precio sean enteros positivos.
    # Función: evitamos publicar importes imposibles o conteos negativos.
    for campo in ("precio_cop", "opiniones", "ventas_minimas"):
        if not isinstance(registro[campo], int) or registro[campo] <= 0:
            raise ValueError(f"El campo {campo} debe ser un entero positivo.")
    return True
