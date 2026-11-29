# Preparación del equipo sin descargar bibliotecas

La Evidencia 3 de **Programación para Análisis de Datos** incorpora los paquetes de Python realmente necesarios dentro de `ea3/paquetes_offline/`. El código académico, la captura HTML de referencia y los archivos web también se incluyen.

**Bibliotecas ya incluidas:**

| Paquete | Versión fijada | Función |
|---|---:|---|
| `beautifulsoup4` | 4.14.3 | Recuperar el registro estructurado del HTML histórico |
| `soupsieve` | 2.8.4 | Interpretar selectores CSS usados por BeautifulSoup |
| `typing-extensions` | 4.16.0 | Compatibilidad de tipos exigida por BeautifulSoup |

Los tres archivos son ruedas `.whl` universales para Python (`py3-none-any`), sin binarios dependientes de Windows. Conservan sus metadatos y textos de licencia originales. El total ocupa aproximadamente 190 KiB, mucho menos que copiar un ambiente virtual entero.

## Instrucción única desde PowerShell

Primero, extraiga completo `Gomez_Pablo_Actividad_EA3_Proyecto_Completo.zip` bajo la carpeta de la actividad. Abra una terminal en el directorio `EA3_Programacion_Analisis_Datos` que contiene el iniciador. Ejecute:

```powershell
powershell -NoProfile -ExecutionPolicy Bypass -File .\INICIAR_EA3_VSCODE.ps1
```

El iniciador prepara un entorno Python en `%LOCALAPPDATA%\IU_Digital_Programacion_Analisis_Datos_EA3\venv`, **no en Google Drive**. Evita sincronizar cientos de pequeños archivos. La orden de instalación que usa internamente es:

```powershell
python -m pip install --no-index --find-links .\paquetes_offline -r requirements.txt
```

`--no-index` impide consultar PyPI; `--find-links` dirige la instalación a las ruedas incluidas. No se descarga ningún paquete, y los intentos posteriores utilizan el mismo entorno.

## Qué queda configurado

Una vez terminada la ejecución, VS Code recibe un archivo `.vscode/settings.json` con la ruta exacta al Python de la EA3. Los archivos `.vscode/launch.json` y `.vscode/extensions.json` ofrecen configuraciones de depuración y extensiones recomendadas. La terminal guarda un registro en `ea3/evidencias/09_validacion_local_powershell.txt`; la web queda construida en `ea3/dist/index.html`.

**No se incluyen Python ni Visual Studio Code.** Ambos deben estar previamente instalados. La extensión Jupyter de VS Code y un kernel pueden ser necesarios para ejecutar interactivamente el notebook; sin embargo, el archivo `.ipynb` ya contiene salidas de ejecución y puede leerse sin instalar un servidor Jupyter.

La conexión a Internet es necesaria solo en la etapa final, cuando se efectúe `git push`, se ejecute el workflow en GitHub y se compruebe GitHub Pages. Las pruebas locales no acreditan por sí solas la publicación pública.
