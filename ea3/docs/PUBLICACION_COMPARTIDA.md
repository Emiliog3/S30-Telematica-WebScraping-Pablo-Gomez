
## Publicacion conjunta de las evidencias 2 y 3

El repositorio conserva la EA2 en la raiz del sitio GitHub Pages.
La EA3 se publica en el subdirectorio ea3/.

Los workflows coordinan sus trabajos de despliegue mediante un
grupo de concurrencia comun. Ambos preparan los recursos necesarios
para conservar las dos aplicaciones disponibles.

La EA3 instala sus tres dependencias desde paquetes_offline,
sin descargar nuevamente las bibliotecas desde PyPI.

Esta configuracion debe verificarse mediante los resultados reales
de GitHub Actions y los enlaces publicos de ambas aplicaciones.
