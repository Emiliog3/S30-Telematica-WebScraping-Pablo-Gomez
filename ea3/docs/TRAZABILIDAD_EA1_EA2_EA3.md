# Trazabilidad técnica y académica entre las evidencias 1, 2 y 3

## Identificación correcta

- **Asignatura:** Programación para Análisis de Datos, IU Digital.
- **Docente de la asignatura:** Andrés Felipe Palacio.
- **Curso:** PREICA2602B020048.
- **Estudiante:** Pablo Emilio Gómez Gómez.
- **Proyecto actual:** Evidencia de aprendizaje 3, optimización de procesos de desarrollo.

**Precisión importante:** el informe y el repositorio de la primera evidencia conservan una portada e identificación de Telemática, debido al origen de ese caso. La segunda evidencia ya identifica correctamente Programación para Análisis de Datos. La presente EA3 se redactó exclusivamente para **Programación para Análisis de Datos**. Solo reutiliza el código y las observaciones técnicas del estudio de caso que efectivamente continuaron entre evidencias.

| Etapa | Qué se hizo | Qué se conserva | Qué aporta EA3 |
|---|---|---|---|
| EA1 | Comparación de BeautifulSoup, Selenium y Scrapy con un router TP-Link Archer C64 en Mercado Libre. | El conjunto de ocho variables, el respaldo HTML académico, la fecha de observación, los tiempos y la completitud. | Visualiza las mediciones y permite descargarlas en CSV/JSON. |
| EA2 | Git, GitHub, rama, pull request, ocho pruebas, pipeline inicial y un primer tablero en Pages. | El modelo de datos, la lectura de JSON-LD, validación y criterio de reproducibilidad; el repositorio actual. | Separa tareas de calidad, construcción y despliegue, sube a 24 pruebas y añade verificación HTTP. |
| EA3 | Aplicación web simple y despliegue automatizado con GitHub Actions. | Todas las decisiones anteriores que tienen relevancia para el proyecto. | Gráficas interactivas, simulador, informes, documentación granular, nueva canalización y verificación de publicación en nube. |

## Valores que sí tienen soporte histórico

| Variable o método | Valor documentado | Alcance |
|---|---:|---|
| Precio del producto | COP 112.285 | Corte académico del 25/10/2026. |
| Calificación | 4,8/5 | La misma ficha conservada. |
| Opiniones | 1.282 | Conteo histórico. |
| Ventas mínimas | 1.000 | Mínimo indicado, no total exacto. |
| BeautifulSoup: completitud | 100 % | Prueba sobre respaldo académico. |
| Selenium: completitud | 100 % | Prueba sobre respaldo académico. |
| Scrapy: completitud | 87,5 % | Prueba sobre respaldo académico. |
| BeautifulSoup: tiempo | 2,8731 segundos | Una ejecución histórica. |
| Selenium: tiempo | 7,9741 segundos | Una ejecución histórica. |
| Scrapy: tiempo | 6,2103 segundos | Una ejecución histórica. |

Estos resultados no permiten inferir que una biblioteca sea mejor en todos los sitios ni afirmar que el artículo siga teniendo el mismo precio. Se presentan como **datos del ejercicio académico**.

## Repositorios y antecedentes recuperados

- Repositorio técnico utilizado: https://github.com/Emiliog3/S30-Telematica-WebScraping-Pablo-Gomez
- Código EA2: https://github.com/Emiliog3/S30-Telematica-WebScraping-Pablo-Gomez/tree/main/ea2
- Pull request EA2, fusionado: https://github.com/Emiliog3/S30-Telematica-WebScraping-Pablo-Gomez/pull/1
- Workflow anterior, ejecución satisfactoria registrada: https://github.com/Emiliog3/S30-Telematica-WebScraping-Pablo-Gomez/actions/runs/42753590264

**Los enlaces anteriores acreditan antecedentes de EA2, no el despliegue de EA3.** Los nuevos identificadores de commit, pull request, ejecución y página pública deberán recogerse del repositorio cuando se publique la tercera evidencia.

## Integridad y protección de trabajos anteriores

Se añade una carpeta `ea3/` nueva al repositorio existente y un archivo YAML nuevo. No es necesario cambiar el código fuente de EA1 o EA2, borrar commits, reiniciar ramas ni alterar el histórico de entregas. Antes de publicar se deben conservar una copia de seguridad y un registro del cambio realizado. Si se requiere actualizar un script compartido, debe justificarse en el informe y revisarse como parte del pull request.
