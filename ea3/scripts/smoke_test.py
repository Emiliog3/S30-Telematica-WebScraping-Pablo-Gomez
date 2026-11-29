"""Verificación HTTP real en localhost de los recursos que publicará GitHub Pages."""

# Lectura: socketserver sirve para atender solicitudes mientras probamos la página.
# Función: no requerimos instalar un servidor de desarrollo adicional.
import functools
import http.server
import socketserver
import threading
import urllib.request
from pathlib import Path

# Lectura: definimos dónde está el directorio de publicación.
# Función: la comprobación se hace sobre los mismos archivos generados por Python.
RAIZ = Path(__file__).resolve().parents[1]
DESTINO = RAIZ / "dist"
RECURSOS = ("index.html", "assets/styles.css", "assets/app.js", "assets/marca.svg",
            "datos/registro.json", "datos/metricas.csv", "datos/producto.csv")


def verificar_http():
    """Solicita siete recursos a un servidor local y valida HTTP 200."""
    # Lectura: elegimos un puerto asignado automáticamente por el sistema operativo.
    # Función: evitamos conflictos con otras aplicaciones abiertas en el computador.
    servidor_archivos = functools.partial(http.server.SimpleHTTPRequestHandler, directory=str(DESTINO))
    with socketserver.TCPServer(("127.0.0.1", 0), servidor_archivos) as servidor:
        hilo = threading.Thread(target=servidor.serve_forever, daemon=True)
        hilo.start()
        try:
            for recurso in RECURSOS:
                ruta = f"http://127.0.0.1:{servidor.server_address[1]}/{recurso}"
                with urllib.request.urlopen(ruta, timeout=10) as respuesta:
                    contenido = respuesta.read()
                    if respuesta.status != 200 or not contenido:
                        raise RuntimeError(f"La respuesta HTTP de {recurso} no es válida.")
                    print(f"HTTP {respuesta.status}: {recurso} ({len(contenido)} bytes)")
        finally:
            servidor.shutdown()
            hilo.join(timeout=10)
    print("Comprobación HTTP local aprobada. No equivale aún a un despliegue público.")


if __name__ == "__main__":
    verificar_http()
