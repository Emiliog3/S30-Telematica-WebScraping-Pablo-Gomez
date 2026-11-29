# Despliegue real de la aplicación web en GitHub Pages

**Estado al preparar los documentos:** aplicación construida y comprobada localmente. **El despliegue público de la EA3 todavía requiere integrar el código y comprobar la ejecución del workflow.**

## 1. Plataforma y arquitectura del servicio

GitHub Pages es el servicio de alojamiento estático empleado para publicar HTML, CSS, JavaScript y archivos descargables. La solución procesa los datos en Python durante la construcción y no requiere un backend permanente. Esta elección satisface el despliegue de una aplicación web simple en un servicio de alojamiento en la nube, pero no pretende representar un servidor Python desplegado.

**Origen:** repositorio `https://github.com/Emiliog3/S30-Telematica-WebScraping-Pablo-Gomez`  
**Rama de publicación:** `main`  
**Carpeta de código:** `ea3/`  
**Archivo de automatización:** `.github/workflows/ea3-ci-cd.yml`, en la raíz del repositorio  
**Artefacto:** `ea3/dist/`  
**Entorno GitHub:** `github-pages`  
**URL prevista:** `https://emiliog3.github.io/S30-Telematica-WebScraping-Pablo-Gomez/` (verificar al finalizar)

## 2. Preparación del equipo y del repositorio

1. Abrir Visual Studio Code y la carpeta de trabajo `G:\Mi unidad\15. ING. DE SOFTWARE Y DATOS\06. PROGRAMACIÓN PARA ANÁLISIS DE DATOS\ACTIVIDADES\ACTIVIDAD 03`.
2. Extraer allí el paquete completo de la EA3 y ejecutar `INICIAR_EA3_VSCODE.ps1`: el script creará el entorno virtual fuera de Google Drive, instalará las tres ruedas incluidas sin Internet y configurará Visual Studio Code.
3. Comprobar en la bitácora del iniciador que las 24 pruebas, la construcción y las siete verificaciones HTTP locales finalizaron correctamente.
4. Clonar el repositorio existente en una carpeta local independiente si aún no hay una copia de trabajo. No reiniciar un repositorio vacío ni reemplazar el contenido original.
5. Copiar únicamente `ea3/` al directorio raíz del clon y el archivo `ea3-ci-cd.yml` a `.github/workflows/`, preservando los demás workflows.
6. Crear una rama con un nombre descriptivo, por ejemplo `ea3/web-app-actions-pages`, registrar los archivos con `git add`, `git commit` y `git push` y abrir un pull request hacia `main`.
7. Comprobar los trabajos automáticos **calidad** y **construir** en la validación del pull request, antes de fusionarlo.

## 3. Parámetros de configuración en GitHub

En el repositorio, abrir **Settings → Pages → Build and deployment**. La opción **Source** debe ser **GitHub Actions**, no «Deploy from a branch», para que el workflow controle la publicación. Si el entorno `github-pages` tiene reglas de protección, comprobar que permite despliegues desde `main`.

No se requiere pagar alojamiento externo, configurar dominio personalizado, abrir puertos ni almacenar contraseñas de servicios. GitHub entrega automáticamente el token transitorio de la ejecución. El trabajo `desplegar` solicita exclusivamente los permisos `pages: write` y `id-token: write`. El entorno de ejecución utiliza Python 3.12 en `ubuntu-latest` y el navegador del usuario ejecuta el JavaScript estático.

## 4. Procedimiento de puesta en producción

Una vez aprobada la rama, fusionar el pull request en `main`. Abrir **Actions → EA3 - calidad, construccion y despliegue web**. Deben completarse correctamente, en este orden, los trabajos `calidad`, `construir` y `desplegar`. En el trabajo de publicación, revisar el enlace `page_url` o el enlace mostrado por GitHub para el entorno **github-pages**.

Visitar esa URL desde una ventana privada del navegador y comprobar, como mínimo, que están presentes: el título «Observatorio C64», los cuatro indicadores de la ficha del router, las tres barras comparativas, los botones Completitud/Tiempo, el control de descuentos y los enlaces de descarga de CSV y JSON. Descargar `datos/registro.json` y comprobar el valor `2026-10-25` en `procedencia.fecha_corte`. Esta comprobación es **posterior al despliegue** y no debe confundirse con los ensayos de localhost.

## 5. Matriz de variables de entorno y ajustes

| Ajuste | Dónde se define | Valor |
|---|---|---|
| Python del pipeline | YAML `env.PYTHON_VERSION` | `3.12` |
| Sistema de ejecución | YAML `runs-on` | `ubuntu-latest` |
| Rama de publicación | YAML `push.branches` y condición `if` | `main` |
| Ruta de web construida | `python -m src.construccion --salida dist` | `ea3/dist/` |
| Variables secretas de aplicación | No aplican | Ninguna |
| Servicio de alojamiento | Settings → Pages | GitHub Actions |
| Entorno de publicación | YAML `environment.name` | `github-pages` |
| Permisos de publicación | YAML job `desplegar` | `pages: write`, `id-token: write` |
| Dominio personalizado | No requerido | Dominio estándar `github.io` |
| Base de datos, contenedores, servidores | No requeridos | Aplicación estática |

## 6. Capturas que completan la evidencia de despliegue

Las evidencias locales ya incluidas son `01_aplicacion_local_escritorio.png` y `02_aplicacion_local_movil.png`. Las siguientes capturas se obtendrán únicamente **cuando exista una ejecución pública real**, para no fabricar soportes:

- `03_github_actions_ea3_success.png`: lista de las ejecuciones con estado `success`.
- `04_pruebas_24_ok.png`: registro de las veinticuatro pruebas en `calidad`.
- `05_construccion_http_200.png`: registro de los siete recursos validados en `construir`.
- `06_despliegue_pages_success.png`: trabajo `desplegar` exitoso y URL efectiva.
- `07_configuracion_pages.png`: pantalla de Settings que indique `GitHub Actions`.
- `08_pagina_publicada.png`: sitio abierto desde `github.io`, con URL visible.

**En el informe:** sustituir la indicación de «pendiente de comprobación pública» por resultados verificados, agregar la URL del run, la URL del sitio y las capturas correspondientes. Conservar una copia PDF final después de insertar esas evidencias.

## 7. Riesgos y consideraciones específicas del repositorio

El flujo de la EA2 publica en el mismo sitio de GitHub Pages. Como Pages mantiene un único destino activo para este repositorio, ejecutar posteriormente el flujo viejo podría hacer que la web de EA2 vuelva a ocupar la página inicial. Para esta actividad, el último despliegue verificado debe corresponder a EA3. No se recomienda eliminar el historial de la EA2, porque demuestra continuidad y trazabilidad.

Otro riesgo es que los usuarios confundan el corte del 25 de octubre de 2026 con precios actuales. La web muestra una advertencia explícita y almacena `tipo_dato: histórico_académico_no_actual` en el JSON. El gráfico de tiempos representa solo la medición disponible de la EA1, sin pretender extraer conclusiones generales sobre rendimiento.

## 8. Prueba de aceptación de la publicación

Se considera **publicación verificada** solo cuando: a) el trabajo `desplegar` finaliza correctamente; b) el enlace público responde; c) la aplicación carga sus recursos; d) los controles de JavaScript funcionan; e) los archivos JSON y CSV se descargan; y f) se conservan los enlaces y capturas de las comprobaciones. El éxito local, aunque necesario, no sustituye estas seis verificaciones.
