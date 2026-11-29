# Lectura comentada y comprobación del pipeline CI/CD de la EA3

**Asignatura:** Programación para Análisis de Datos · **Docente:** Andrés Felipe Palacio  
**Archivo técnico:** `.github/workflows/ea3-ci-cd.yml`, situado en la raíz **del repositorio GitHub**, no dentro de `ea3`.

## 1. Qué problema resuelve el workflow

En la EA2 la automatización generaba un tablero HTML sencillo después de ejecutar ocho pruebas. La EA3 agrega una aplicación más completa, con datos comparativos de la EA1 y controles que se ejecutan en JavaScript; por eso ahora se comprueba tanto el procesamiento como la construcción y las respuestas HTTP del sitio. El pipeline está dividido en **calidad**, **construir** y **desplegar**, de manera que los dos primeros pasos se hacen también al revisar un pull request, pero solo el código integrado en `main` puede publicarse.

El servicio que almacena y sirve los archivos web es **GitHub Pages**. La aplicación es estática por diseño: las reglas de análisis se ejecutan en Python antes de publicar, mientras que el navegador ofrece los gráficos y la simulación sin necesitar credenciales o procesos residentes en un servidor.

## 2. Cómo se lee el archivo YAML

| Código del workflow | Cómo se lee | Para qué sirve |
|---|---|---|
| `name:` | Nombre visible del flujo. | Distinguir EA3 de la automatización previa de EA2. |
| `on:` | Eventos que activan la ejecución. | Iniciar comprobaciones con `push`, `pull_request` o manualmente. |
| `push: branches: [main]` | Se atienden los cambios que ingresan a `main`. | Publicar solo después de integrar el código. |
| `pull_request: branches: [main]` | Se revisan propuestas destinadas a `main`. | Detectar errores antes de fusionar la rama. |
| `paths:` | Lista de rutas que interesan al proyecto. | No ejecutar EA3 si se modifica una actividad ajena. |
| `workflow_dispatch:` | Permite ejecutarlo con el botón **Run workflow**. | Repetir manualmente una comprobación cuando sea necesario. |
| `env: PYTHON_VERSION: '3.12'` | Se define la versión común de Python. | Evitar discrepancias entre distintas etapas de GitHub Actions. |
| `permissions: contents: read` | El token puede leer código, pero no modificarlo. | Restringir permisos innecesarios en calidad y construcción. |
| `concurrency:` | Identifica ejecuciones que comparten un destino. | Evitar que dos publicaciones EA3 se ejecuten a la vez. |
| `jobs:` | Relación de trabajos independientes. | Separar con claridad las responsabilidades de CI y CD. |
| `runs-on: ubuntu-latest` | Se utiliza un ejecutor Linux administrado por GitHub. | Disponer de un entorno desechable y reproducible. |
| `timeout-minutes: 10` | Duración máxima permitida al trabajo. | Evitar ejecuciones bloqueadas de forma indefinida. |
| `steps:` | Instrucciones que se ejecutan en orden dentro de un trabajo. | Mantener identificables las tareas y sus errores. |
| `uses: actions/checkout@v6` | GitHub descarga el contenido del commit. | Disponer del código que se está comprobando. |
| `uses: actions/setup-python@v5` | Se instala/configura Python en el ejecutor. | Utilizar la misma versión en la ejecución automática. |
| `cache: pip` | Se reutiliza una caché de paquetes cuando procede. | Reducir instalaciones repetidas sin guardar credenciales. |
| `cache-dependency-path:` | Señala el archivo que define los paquetes. | Invalidar la caché cuando cambian las dependencias. |
| `run:` | Ejecución de un comando de shell. | Instalar, comprobar y construir el proyecto. |
| `needs: calidad` | Construcción depende de las pruebas anteriores. | No empaquetar una aplicación que ha fallado. |
| `working-directory: ea3` | Cambia la carpeta donde comienza el comando. | Permitir `python -m src.construccion` con importaciones correctas. |
| `if:` | Condición para ejecutar un paso o trabajo. | Publicar solo desde `main` y nunca desde un pull request. |
| `upload-artifact@v4` | Guarda una copia de los resultados construidos. | Facilitar la auditoría y descarga de la salida. |
| `upload-pages-artifact@v3` | Empaqueta el directorio para Pages. | Poner la web validada a disposición del trabajo de despliegue. |
| `environment: github-pages` | Identifica el entorno de publicación. | Asociar el despliegue con su URL y las reglas de protección. |
| `pages: write` | Permite crear publicaciones de Pages. | Conceder escritura solo al trabajo que publica. |
| `id-token: write` | Habilita el token de identidad de la ejecución. | Cumplir el mecanismo de autenticación de Pages. |
| `uses: actions/deploy-pages@v4` | Publica el artefacto aprobado. | Completar el despliegue real del sitio. |

En YAML la sangría **no es estética**: establece jerarquías. Por ejemplo, `steps` debe estar contenido en el trabajo correcto y `with` debe permanecer dentro de la acción a la que corresponde. Se usa una indentación de dos espacios para que el archivo pueda ser interpretado por GitHub.

## 3. Descripción paso por paso de cada trabajo

### 3.1. Trabajo «calidad»: integración continua

Primero, `actions/checkout@v6` sitúa los archivos del commit dentro del ejecutor. Luego `actions/setup-python@v5` selecciona Python 3.12 y habilita la caché de `pip`. El comando `python -m pip install --disable-pip-version-check -r ea3/requirements.txt` instala BeautifulSoup, que se necesita para interpretar el HTML. La opción `--disable-pip-version-check` reduce ruido en los registros, pero no desactiva ninguna comprobación de seguridad del proyecto.

El comando `python -m compileall -q ea3/src ea3/tests ea3/scripts` analiza la sintaxis de los archivos Python. Después, `python -m unittest discover -s ea3/tests -v` descubre todos los métodos que comienzan por `test_` y registra su resultado. En este proyecto son **24 casos**, que comprueban datos heredados, manejo de errores, rangos, CSV, HTML, JSON y consistencia. Si alguna prueba falla, GitHub no ejecuta los trabajos dependientes.

### 3.2. Trabajo «construir»: generación y pruebas HTTP

La condición `needs: calidad` impide continuar cuando las comprobaciones fallaron. En el directorio `ea3` se ejecuta `python -m src.construccion --salida dist`: se obtiene el contenido de la muestra HTML, se revisan las métricas originales, se generan tres descargas estructuradas y se crea el HTML principal junto con CSS, JavaScript e icono. Los archivos se almacenan en `ea3/dist/`.

Después, `python scripts/smoke_test.py` levanta un servidor HTTP **local** en un puerto libre y solicita siete recursos del sitio: HTML, CSS, JavaScript, SVG, registro JSON y dos CSV. Cada recurso debe responder con HTTP 200 y contener datos. Este control prueba que los archivos se sirven correctamente; no equivale a comprobar la nube.

El paso `actions/upload-artifact@v4` guarda una copia auditable de la construcción durante 30 días, con el nombre `ea3-aplicacion-validada`. Finalmente, solo si el código está en `main`, `actions/upload-pages-artifact@v3` prepara la misma carpeta para GitHub Pages. El archivo oculto `.nojekyll` se conserva al preparar el paquete.

### 3.3. Trabajo «desplegar»: entrega continua

El trabajo solo se ejecuta cuando la referencia es `refs/heads/main` y el evento no es un pull request. También exige que hayan terminado satisfactoriamente **calidad** y **construir**. En este punto se habilitan dos permisos específicos: `pages: write`, para publicar el sitio, e `id-token: write`, para acreditar la identidad del workflow ante el servicio de despliegue.

`actions/deploy-pages@v4` utiliza el artefacto construido y comunica su resultado en GitHub Actions. La expresión `${{ steps.publicacion.outputs.page_url }}` recoge la dirección informada por el propio despliegue. No se inventan URLs ni se considera el proceso exitoso hasta leer el estado real del job y visitar la página desde un navegador.

## 4. Configuración de variables y credenciales

| Elemento | Valor o manejo | Justificación |
|---|---|---|
| `PYTHON_VERSION` | `3.12` en `env` | Homogeneiza los ejecutores. |
| `GITHUB_REF` | Variable automática de GitHub | Permite comprobar la rama desde la que se publica. |
| `GITHUB_TOKEN` | Generado por GitHub para cada ejecución | No debe copiarse ni guardarse en los archivos del proyecto. |
| `pages: write` | Permiso del trabajo `desplegar` | Necesario para publicar en Pages. |
| `id-token: write` | Permiso del trabajo `desplegar` | Necesario para el procedimiento de identidad OIDC. |
| API keys, contraseñas, tokens personales | **No requeridos** | La web solo procesa archivos académicos de libre consulta. |
| URL pública | Informada por el paso de despliegue | Solo se confirma después de ejecutar EA3 en GitHub. |

No se emplean variables secretas ni se escribe información sensible en los registros. Se evita `pull_request_target`, que sería innecesario y aumentaría el riesgo de ejecutar código no confiable con permisos elevados.

## 5. Evidencia que debe conservarse al ejecutar en GitHub

Para cumplir la rúbrica, cuando se publique la aplicación deben archivarse capturas **auténticas** y legibles de: (a) la sección **Actions** con la ejecución de EA3 terminada; (b) el trabajo **calidad**, donde se vean las 24 pruebas; (c) **construir**, con la generación y los siete HTTP 200; (d) **desplegar**, con estado `success`; (e) **Settings → Pages**, con fuente `GitHub Actions`; y (f) la aplicación abierta mediante su URL pública.

Guarde esas seis imágenes en `ea3/evidencias/` y anote en el informe la URL real de la ejecución y la del despliegue. Las capturas locales disponibles en este paquete son **anteriores al despliegue público** y llevan esa denominación deliberadamente.

## 6. Fallas frecuentes y diagnóstico

| Mensaje o situación | Causa posible | Revisión recomendada |
|---|---|---|
| No aparece «EA3» en Actions | El YAML no está en `.github/workflows/` de la raíz; o no se ha integrado | Verificar ruta y commit. |
| `ModuleNotFoundError: bs4` | No se instalaron las dependencias | Revisar `pip install -r ea3/requirements.txt`. |
| Error de ruta del snapshot | Se ejecutó desde un directorio diferente al esperado | Usar `working-directory: ea3` o rutas absolutas del módulo. |
| Fallan las pruebas | Cambios en fuentes históricas o validaciones | Consultar el método `test_...` que falló; no ocultar el error. |
| HTTP 404 en Pages | Pages no está configurado para Actions, faltan permisos o aún no finaliza el deploy | Revisar Settings → Pages y el job `desplegar`. |
| Aparece el tablero antiguo EA2 | EA2 también publica en el mismo destino de Pages | Consultar la última publicación y ejecutar nuevamente el flujo EA3 si corresponde. |
| No se genera la web | Falla del HTML, JSON-LD o las métricas | Reproducir `python -m src.construccion --salida dist` localmente. |

## 7. Referencias técnicas

GitHub. (s. f.). *Using custom workflows with GitHub Pages*. https://docs.github.com/en/pages/getting-started-with-github-pages/using-custom-workflows-with-github-pages

GitHub. (s. f.). *Secure use reference*. https://docs.github.com/en/actions/reference/security/secure-use

Python Software Foundation. (s. f.). *unittest — Unit testing framework*. https://docs.python.org/3/library/unittest.html


## Instalación local reproducible sin red

El comando de GitHub Actions instala las versiones fijadas por `ea3/requirements.txt` en el ejecutor Linux de GitHub y utiliza su caché de paquetes. Para la computadora del estudiante se ha dispuesto una vía distinta y más rápida: tres archivos `.whl` incluidos dentro de `ea3/paquetes_offline/`, junto con el script `INICIAR_EA3_VSCODE.ps1`. Allí se usa `pip --no-index --find-links` para no realizar solicitudes de Internet. **El resultado esperado es idéntico en versiones**, pero se evita sincronizar entornos virtuales en Google Drive. El entorno local se configura automáticamente en `%LOCALAPPDATA%`.
