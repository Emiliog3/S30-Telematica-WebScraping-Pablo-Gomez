# Observatorio C64: analítica y despliegue continuo con GitHub Actions

**Evidencia de aprendizaje 3: Optimización de procesos de desarrollo**  
Institución Universitaria Digital de Antioquia (IU Digital) · Ingeniería de Software y Datos  
**Asignatura:** Programación para Análisis de Datos · **Curso:** PREICA2602B020048  
**Docente:** Andrés Felipe Palacio · **Estudiante:** Pablo Emilio Gómez Gómez  
**Desarrollo académico:** Bogotá D. C., noviembre de 2026

## 1. Introducción y continuidad

Este proyecto completa una nueva etapa del estudio de caso del **router TP-Link Archer C64**, presentado en la EA1 y reutilizado en la EA2. La primera evidencia comparó BeautifulSoup, Selenium y Scrapy; la segunda incorporó Git, GitHub, ocho pruebas unitarias y un primer pipeline; la tercera desarrolla una **aplicación web interactiva** con veinticuatro verificaciones, una nueva canalización CI/CD y un procedimiento específico de despliegue en la nube mediante **GitHub Pages**.

No es una tienda ni un servicio de consulta comercial en tiempo real. El HTML incluido es el **respaldo académico histórico del 25 de octubre de 2026**, y las métricas de las tres bibliotecas proceden de una ejecución documentada el 26 de octubre de 2026. Esta distinción aparece tanto en la aplicación como en los archivos descargables.

## 2. Qué hace la aplicación

- Recupera y valida ocho datos: título, marca, modelo, precio, moneda, calificación, opiniones y ventas mínimas.
- Muestra la ficha histórica con advertencias visibles sobre la procedencia de las cifras.
- Compara **completitud** y **tiempo de ejecución** de BeautifulSoup, Selenium y Scrapy a partir de la misma medición original.
- Ofrece un simulador local para calcular descuentos hipotéticos sin modificar los datos de origen.
- Entrega archivos CSV y JSON que facilitan la comprobación del procesamiento.
- Puede ejecutarse en una computadora con VS Code y publicarse en GitHub Pages sin API, tokens personales ni base de datos externa.

## 3. Requisitos e instalación sin descargas de librerías

**Requisitos previos:** Windows con Python 3.12 o 3.13 y Visual Studio Code. Git solo se necesita durante la publicación. La aplicación puede construirse sin red. El notebook ya conserva sus salidas y se puede inspeccionar sin ejecutar sus celdas; para ejecutar celdas interactivamente, VS Code podría requerir una extensión Jupyter y un kernel Python.

Este paquete ya contiene en `paquetes_offline/` las ruedas de **BeautifulSoup 4.14.3**, **soupsieve 2.8.4** y **typing_extensions 4.16.0**, junto con sus licencias originales. Estas son todas las bibliotecas Python externas utilizadas por el núcleo de la aplicación. No requiere Selenium, Scrapy, Pandas, NumPy, Java ni controladores de Chrome, porque la EA3 automatiza una captura académica reproducible y reutiliza las métricas históricas de EA1.

Desde PowerShell, en la carpeta que contiene `INICIAR_EA3_VSCODE.ps1`, basta ejecutar **un comando**:

```powershell
powershell -NoProfile -ExecutionPolicy Bypass -File .\INICIAR_EA3_VSCODE.ps1
```

El script crea un entorno virtual fuera de Google Drive, en `%LOCALAPPDATA%\IU_Digital_Programacion_Analisis_Datos_EA3\venv`, instala únicamente las ruedas locales con `pip --no-index`, verifica la sintaxis, ejecuta las 24 pruebas, construye `dist`, comprueba siete rutas HTTP y configura el intérprete de Visual Studio Code. En las ejecuciones siguientes reutiliza ese entorno, por lo que no vuelve a descargar ni reinstalar paquetes existentes.

Si alguien prefiere ejecutar los comandos por separado, desde `ea3/`, la instalación sin Internet equivale a:

```powershell
py -m venv .venv
.\.venv\Scripts\python.exe -m pip install --no-index --find-links .\paquetes_offline -r requirements.txt
.\.venv\Scripts\python.exe -m unittest discover -s tests -v
.\.venv\Scripts\python.exe -m src.construccion --salida dist
.\.venv\Scripts\python.exe scripts/smoke_test.py
```

No es necesario activar el entorno ni hacer `pip install --upgrade pip`. Solo la publicación en GitHub Pages requiere Internet.

## 4. Estructura del proyecto

```text
<raíz del repositorio GitHub>/
├── .github/
│   └── workflows/
│       └── ea3-ci-cd.yml          # Se coloca en la raíz real del repositorio.
└── ea3/
    ├── datos/
    │   ├── snapshot_ea1.html      # Copia académica proveniente de EA2.
    │   └── metricas_ea1.csv      # Mediciones conservadas de EA1.
    ├── src/
    │   ├── extraccion.py         # BeautifulSoup y validación del registro.
    │   ├── analisis.py           # Validación de métricas y metadatos.
    │   └── construccion.py       # Genera la aplicación y las descargas.
    ├── web/
    │   ├── index.template.html   # Interfaz antes de insertar el modelo.
    │   ├── styles.css            # Diseño adaptable y accesible.
    │   ├── app.js                # Gráficas y descuento interactivos.
    │   └── marca.svg             # Identificador visual propio.
    ├── tests/test_ea3.py         # 24 pruebas unitarias.
    ├── scripts/smoke_test.py     # Siete solicitudes HTTP 200 locales.
    ├── dist/                     # Carpeta generada para GitHub Pages.
    ├── docs/                     # Explicación, rúbrica y trazabilidad.
    ├── evidencias/               # Capturas locales y luego públicas.
    ├── Gomez_Pablo_Actividad_EA3.ipynb
    ├── Gomez_Pablo_Actividad_EA3.docx
    ├── Gomez_Pablo_Actividad_EA3.pdf
    ├── paquetes_offline/           # Tres ruedas Python listas para instalar sin red.
    ├── requirements.txt
    └── README.md
```

## 5. Metodología de scraping

La extracción se realiza sobre la **misma captura HTML académica** utilizada en la EA2. BeautifulSoup inspecciona un bloque JSON-LD con entidad `Product` para obtener título, marca, modelo, precio, moneda, calificación y opiniones; el campo de ventas se interpreta del subtítulo HTML. El programa valida los ocho campos, rechaza registros incompletos y conserva fecha y URL. Las métricas comparativas de BeautifulSoup, Selenium y Scrapy proceden del CSV obtenido durante la EA1 y **no se recalculan como si fueran medidas nuevas**.

No se realizan solicitudes automatizadas actuales a Mercado Libre ni se intenta eludir CAPTCHA, autenticación o restricciones de acceso.

## 6. Automatización con GitHub Actions

El workflow **`.github/workflows/ea3-ci-cd.yml`** se activa en `push` y `pull_request` orientados a `main` cuando cambia la carpeta `ea3` o el propio workflow. También admite ejecución manual.

1. **calidad**: descarga el repositorio, prepara Python 3.12, instala BeautifulSoup, compila módulos y ejecuta las **24 pruebas unitarias**.
2. **construir**: depende de `calidad`; genera `dist/`, realiza siete pruebas HTTP en un servidor local y guarda la web como artefacto descargable de la ejecución.
3. **desplegar**: únicamente desde `main` y después de aprobar las etapas anteriores; publica el directorio `ea3/dist` mediante GitHub Pages.

El token de GitHub solo tiene permiso de lectura durante las pruebas; la escritura para Pages y el permiso OIDC se conceden únicamente al trabajo de publicación. No se necesita un secreto de aplicación ni una variable de entorno confidencial.

**Explicación detallada de todas las instrucciones, configuraciones, comandos, eventos, jobs, steps y permisos:** [`docs/AUTOMATIZACION_PASO_A_PASO.md`](docs/AUTOMATIZACION_PASO_A_PASO.md).

## 7. Despliegue en la nube

**Alojamiento:** GitHub Pages (sitio web estático, con HTML, CSS y JavaScript). No se afirma que se haya publicado hasta observar un workflow de EA3 exitoso, la URL pública y una comprobación real de la página desplegada.

En el repositorio `Emiliog3/S30-Telematica-WebScraping-Pablo-Gomez`, el directorio `ea3/` debe situarse dentro de `main` y el archivo YAML en `.github/workflows/`. Para autorizar la publicación, en **Settings → Pages → Build and deployment → Source** seleccione **GitHub Actions**. Cree una rama nueva, registre los cambios y abra un pull request; compruebe que `calidad` y `construir` terminan correctamente. Una vez integrado en `main`, GitHub ejecutará el trabajo `desplegar` y entregará la URL de la página.

**Posible dirección después del despliegue:** `https://emiliog3.github.io/S30-Telematica-WebScraping-Pablo-Gomez/`. La dirección existe como estructura del repositorio, pero el contenido de EA3 **no puede considerarse publicado hasta validarlo**.

Atención: este repositorio ya contiene el workflow de la EA2, que también utiliza GitHub Pages. Los flujos escriben sobre un mismo sitio, de manera que ejecutar de nuevo el despliegue antiguo podría reemplazar la web publicada. Se recomienda no volver a disparar manualmente el workflow de EA2 después de desplegar EA3, y comprobar en **Actions** cuál ejecución publicó la versión activa.

**Instrucciones y evidencia de publicación:** [`docs/DESPLIEGUE_EN_NUBE.md`](docs/DESPLIEGUE_EN_NUBE.md).

## 8. Pruebas y resultados

Las verificaciones locales del 18 de noviembre de 2026 aprobaron **24 de 24 pruebas** de unidades, validación y generación de archivos, y **7 de 7 recursos HTTP** devolvieron código 200 en un servidor local. Se examinaron además las interacciones de las gráficas y del simulador en navegador automatizado, tanto en pantalla de escritorio como móvil. Esto acredita la **construcción local**, no sustituye las capturas de la ejecución pública final.

En las métricas históricas de la EA1 sobre el respaldo académico: BeautifulSoup 100 % y 2,8731 s; Selenium 100 % y 7,9741 s; Scrapy 87,5 % y 6,2103 s. Las diferencias solo corresponden a aquella ejecución.

## 9. Archivo Jupyter e informe académico

Abra `Gomez_Pablo_Actividad_EA3.ipynb` con la extensión Jupyter de VS Code y ejecute las celdas en orden. El cuaderno permite explorar la lectura de datos, la validación, el pipeline y la construcción. El informe académico está disponible con la misma nomenclatura en **Word y PDF**, con portada, introducción, caso, objetivos, método, resultados, discusión y referencias APA 7.

## 10. Guías y evidencias

- [`docs/GUIA_LECTURA_DEL_CODIGO.md`](docs/GUIA_LECTURA_DEL_CODIGO.md): cómo leer las instrucciones y para qué sirven, con ejemplos reales de los módulos.
- [`docs/AUTOMATIZACION_PASO_A_PASO.md`](docs/AUTOMATIZACION_PASO_A_PASO.md): interpretación completa del YAML y de los comandos.
- [`docs/DESPLIEGUE_EN_NUBE.md`](docs/DESPLIEGUE_EN_NUBE.md): ajustes del alojamiento y pasos de publicación.
- [`docs/MATRIZ_RUBRICA_EA3.md`](docs/MATRIZ_RUBRICA_EA3.md): correspondencia con los cuatro criterios de calificación.
- [`docs/TRAZABILIDAD_EA1_EA2_EA3.md`](docs/TRAZABILIDAD_EA1_EA2_EA3.md): explicación de la continuidad entre las evidencias.
- [`evidencias/`](evidencias/): capturas de funcionamiento local; agregar allí las capturas públicas cuando GitHub informe el despliegue.

## 11. Conclusiones

La EA3 demuestra cómo transformar un ejercicio de extracción reproducible en una aplicación web consumible desde un navegador, con reglas de calidad que se ejecutan antes de construirla. El pipeline coordina validación, pruebas, generación de artefactos y eventual entrega continua. La publicación final debe comprobarse con evidencia real de GitHub Actions y de la URL pública: una construcción local satisfactoria nunca debe presentarse como despliegue confirmado.

## 12. Referencias (APA 7.ª edición)

GitHub. (s. f.). *Using custom workflows with GitHub Pages*. GitHub Docs. https://docs.github.com/en/pages/getting-started-with-github-pages/using-custom-workflows-with-github-pages

GitHub. (s. f.). *Secure use reference*. GitHub Docs. https://docs.github.com/en/actions/reference/security/secure-use

Python Software Foundation. (s. f.). *unittest — Unit testing framework*. Python documentation. https://docs.python.org/3/library/unittest.html

Richardson, L. (s. f.). *Beautiful Soup documentation*. https://www.crummy.com/software/BeautifulSoup/bs4/doc/

Gómez Gómez, P. E. (2026). *Evidencias de aprendizaje 1 y 2: extracción reproducible y automatización del caso Archer C64* [Código fuente]. GitHub. https://github.com/Emiliog3/S30-Telematica-WebScraping-Pablo-Gomez
