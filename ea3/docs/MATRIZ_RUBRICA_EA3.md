# Matriz de cumplimiento y verificación: EA3 (100 puntos)

**Esta matriz permite preparar una entrega que aspire a la calificación máxima. No constituye una nota otorgada por el profesor.** En particular, el criterio de despliegue no queda completamente acreditado hasta verificar GitHub Actions y el enlace público de EA3.

| Criterio y peso | Requisito del nivel máximo | Archivo o evidencia preparada | Estado actual |
|---|---|---|---|
| **Documentación GitHub Actions: 35 puntos** | Explicación detallada de flujo, configuración, comandos y scripts organizados/comentados. | `.github/workflows/ea3-ci-cd.yml`; `docs/AUTOMATIZACION_PASO_A_PASO.md`; `docs/GUIA_LECTURA_DEL_CODIGO.md`; 24 pruebas en `tests/`. | **Preparado y comprobado localmente**. Falta registrar la ejecución remota de EA3. |
| **Despliegue de servicios: 25 puntos** | Configuración del alojamiento, entorno, variables, ajustes, capturas y enlaces reales de éxito. | `docs/DESPLIEGUE_EN_NUBE.md`; workflow con `environment: github-pages`, permisos, artefacto y job de publicación; capturas locales. | **Pendiente de publicación remota**, capturas y enlaces reales. No se puede cerrar este criterio todavía. |
| **Organización/estructura: 25 puntos** | Proyecto claro y README con introducción, instalación, uso, automatización y despliegue. | `ea3/README.md`; carpetas `src/`, `datos/`, `web/`, `tests/`, `docs/`, `scripts/`, `dist/`, `evidencias/`. | **Preparado y verificado** mediante revisión de estructura y ejecución local. |
| **Calidad de entrega: 15 puntos** | Resultados, conclusiones, código o explicación detallada, nomenclatura y APA última versión. | `Gomez_Pablo_Actividad_EA3.docx`, `.pdf`, `.ipynb`; código Python/JS/HTML/CSS; referencias APA 7; anexos de apoyo. | **Preparado**; debe actualizarse la sección de resultados públicos cuando esté publicada la web. |

## Comprobaciones que sí se ejecutaron antes de la publicación

- Veinticuatro pruebas unitarias (`unittest`): **24/24 aprobadas**.
- Generación del modelo: **ocho campos** del producto y **tres métodos** comparados, sin usar datos comerciales actuales.
- Siete recursos de la web servidos por HTTP local: **7/7 con código 200**.
- Controles interactivos: cambio de completitud a tiempo, simulador de descuento y adaptación de pantalla móvil revisados localmente.
- Capturas locales: `01_aplicacion_local_escritorio.png`, `02_aplicacion_local_movil.png`.

## Verificaciones obligatorias antes de remitir la tarea al docente

- [ ] Abrir `ea3` en Visual Studio Code desde la carpeta real de Google Drive sincronizada.
- [ ] Ejecutar el cuaderno Jupyter de principio a fin y guardar sus salidas.
- [ ] Repetir los comandos de pruebas y construcción en el computador del estudiante.
- [ ] Copiar el código a la raíz **del clon del repositorio**, manteniendo intactas EA1 y EA2.
- [ ] Crear y revisar una rama y un pull request hacia `main`.
- [ ] Verificar en GitHub la ejecución de EA3, con todos los trabajos completados satisfactoriamente.
- [ ] Abrir y probar la URL pública desde el navegador.
- [ ] Adjuntar capturas verídicas del pipeline, la configuración de Pages y la página desplegada.
- [ ] Actualizar el informe con enlaces y capturas de la publicación real, y volver a exportar el PDF.
- [ ] Verificar que la nomenclatura del Word/PDF/Jupyter es `Gomez_Pablo_Actividad_EA3`.
- [ ] Entregar dentro del plazo indicado en Canvas (29 de noviembre de 2026 a las 23:59, horario de la asignatura).

**Resultado esperado:** un informe coherente con el código, las capturas, las ejecuciones y el sitio público. La nota final depende de la valoración de la rúbrica por el docente.
