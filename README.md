# DefectVision — DefectAtlas-20

**Autor:** Paulo Cesar Salinas Alarcon · Universidad Nacional Micaela Bastidas de Apurímac (UNAMBA) · 2026.

## Investigación

Evaluación del impacto de la resolución de imágenes en redes neuronales convolucionales para la clasificación de materiales y defectos superficiales mediante DefectAtlas-20.

Se compararon CNN propia, MobileNetV2 y EfficientNetB0 a 224 y 512 px. Los experimentos complementarios E07–E13 estudian especialización, ajuste fino, TTA y ensembles. El conjunto depurado contiene 13 080 imágenes: 9 150 de entrenamiento, 1 978 de validación y 1 952 de prueba independiente.

## Recursos originales

- [Perfil de experimentación en Kaggle](https://www.kaggle.com/pjgamer).
- [Análisis y particiones](https://www.kaggle.com/code/pjgamer/01-analisis-dataset-defectatlas20).
- [Copia del dataset utilizada](https://www.kaggle.com/datasets/pjgamer/defectatlas-20).
- [DefectAtlas-20 — dataset original](https://doi.org/10.5281/zenodo.21719370).

## Experimentos y notebooks originales

| ID | Metodología / etapa | Notebook original en Kaggle |
| --- | --- | --- |
| 01 | Análisis y particiones del dataset | [Abrir notebook](https://www.kaggle.com/code/pjgamer/01-analisis-dataset-defectatlas20) |
| E01 | CNN propia, 224 px | [Abrir notebook](https://www.kaggle.com/code/pjgamer/02-cnn-propia-defectatlas20-v3) |
| E02 | CNN propia, 512 px | [Abrir notebook](https://www.kaggle.com/code/pjgamer/03-cnn-propia-512-defectatlas20) |
| E03 | MobileNetV2, 224 px | [Abrir notebook](https://www.kaggle.com/code/pjgamer/04-mobilenetv2-224-defectatlas20) |
| E04 | MobileNetV2, 512 px | [Abrir notebook](https://www.kaggle.com/code/pjgamer/05-mobilenetv2-512-defectatlas20) |
| E05 | EfficientNetB0, 224 px | [Abrir notebook](https://www.kaggle.com/code/pjgamer/06-efficientnetb0-224-defectatlas20) |
| E06 | EfficientNetB0, 512 px | [Abrir notebook](https://www.kaggle.com/code/pjgamer/07-efficientnetb0-512-defectatlas20) |
| E07 | EfficientNetB0 especializado en materiales | [Abrir notebook](https://www.kaggle.com/code/pjgamer/09-efficientnetb0-materiales-e07) |
| E08 | EfficientNetB0 multitarea | [Abrir notebook](https://www.kaggle.com/code/pjgamer/10-efficientnetb0-multitarea-e08) |
| E09 | Ensemble | [Abrir notebook](https://www.kaggle.com/code/pjgamer/11-ensemble-defectatlas20-e09) |
| E10 | EfficientNetB3 especializado en materiales | [Abrir notebook](https://www.kaggle.com/code/pjgamer/12-efficientnetb3-materiales-e10) |
| E11 | EfficientNetB3 con fine-tuning | [Abrir notebook](https://www.kaggle.com/code/pjgamer/13-efficientnetb3-finetuning-e11) |
| E12 | Test-Time Augmentation (TTA) | [Abrir notebook](https://www.kaggle.com/code/pjgamer/14-tta-defectatlas20-e12) |
| E13 | Ensemble avanzado | [Abrir notebook](https://www.kaggle.com/code/pjgamer/15-ensemble-avanzado-defectatlas20-e13) |
| 16 | Evaluación científica final | [Abrir notebook](https://www.kaggle.com/code/pjgamer/16-evaluacion-final-defectatlas20) |
| 17 | Grad-CAM e interpretabilidad | [Abrir notebook](https://www.kaggle.com/code/pjgamer/17-gradcam-interpretabilidad-defectatlas20) |
| 18 | Exportación de modelos para DefectVision | [Abrir notebook](https://www.kaggle.com/code/pjgamer/18-exportar-modelos-defectvision) |

Los 17 enlaces fueron proporcionados directamente por el autor, quien confirma que los notebooks son públicos. La numeración conserva los identificadores originales de Kaggle, incluido el salto de 07 a 09; E01–E13 están representados sin omisiones. Para consultar las ejecuciones y los archivos disponibles, abrir el notebook y revisar las versiones guardadas y la sección Output. La accesibilidad de cada destino y sus archivos de salida aún no se ha comprobado de forma independiente.

[Inventario de notebooks y disponibilidad local](notebooks/README.md).

## Resultados de prueba independiente

| Configuración | Exactitud de materiales | Exactitud de defectos | Acierto simultáneo |
| --- | ---: | ---: | ---: |
| E13 Maximum | 83,97 % | 77,00 % | 64,14 % |
| E13 Light | 83,15 % | 75,56 % | 62,50 % |

Fuente: evaluación final archivada de la investigación (1 952 imágenes). No constituyen resultados de validación externa industrial.

## Reproducción

Mantener las particiones y semilla originales; recuperar los notebooks de análisis y entrenamiento E01–E11, ejecutar E12 y E13 y, finalmente, la evaluación 16 y Grad-CAM 17. No utilizar el conjunto de prueba para ajustar hiperparámetros ni umbrales. DefectVision requiere los pesos originales en formato `.keras` para nuevas inferencias.

## Descargar DefectVision v1.1

**[Descargar aplicación completa (ZIP, 2,90 MiB)](https://github.com/231198-P/DefectVision-DefectAtlas20/raw/refs/heads/main/DefectVision_v1.1.zip)**

El ZIP contiene los 212 archivos originales de la aplicación, incluida la interfaz, configuración del ensemble, pruebas y galería de 32 casos con resultados y Grad-CAM archivados. Se verificó su integridad y su coincidencia exacta con el archivo original.

SHA-256: `a362dec08f15b778b5cd8528cc7a278a6cef24429b6e13def470fde213245ebf`.

**Inicio rápido en Windows:** extraer el ZIP, instalar Python 3.11–3.13 de 64 bits si es necesario, abrir la carpeta extraída `DefectVision/` y ejecutar `Iniciar_Windows.bat` para la demostración. Para clasificar fotografías nuevas, recuperar los pesos mediante el notebook 18 y ejecutar `Instalar_Inferencia.bat`, como se explica abajo. Consultar el README incluido en el ZIP y la [atribución de imágenes](DefectVision/ATRIBUCION_DATOS.md).

## DefectVision v1.1: recuperación de los modelos neuronales

La aplicación se distribuye sin los pesos neuronales. La demostración consulta predicciones archivadas de 32 casos de la evaluación independiente; no realiza una nueva inferencia. Para analizar fotografías nuevas se necesitan TensorFlow y los pesos originales.

| Perfil | Modelos requeridos | Tamaño aproximado sin comprimir |
| --- | --- | ---: |
| Light | E05, E06, E08, E11 | 307,75 MB |
| Maximum | Los cuatro de Light más E03, E04, E07, E10 | 531,23 MB |

**Recuperación sin reentrenamiento:**

1. Abrir el [notebook 18 — Exportar modelos DefectVision](https://www.kaggle.com/code/pjgamer/18-exportar-modelos-defectvision).
2. Si los ZIP ya están en Output, descargarlos. En caso contrario, ejecutar una copia con CPU, Internet Off y los outputs originales de E05, E06 y E08 como entradas. Añadir E11 si no se dispone de su archivo separado; para Maximum añadir E03, E04, E07 y E10.
3. Descargar `DefectVision_Modelos_Light_restantes.zip` y `DefectVision_Modelo_E11.zip` (este último si se necesita y está disponible). Para Maximum, descargar adicionalmente `DefectVision_Modelos_Extension_Maximum.zip`.
4. Extraer únicamente los archivos `.keras` en `DefectVision/models/` con sus nombres por experimento (por ejemplo, `E05.keras`).
5. En Windows ejecutar `Instalar_Inferencia.bat` y utilizar el botón «Comprobar modelos» o reiniciar la aplicación.

El notebook 18 busca los modelos por tamaño y SHA-256 exactos, y no genera los paquetes cuyos modelos requeridos falten. No necesita GPU, dataset ni reentrenamiento. No sustituir los pesos por checkpoints diferentes. La inferencia sobre fotografías nuevas aún requiere validación en el equipo de destino. Los archivos de salida de Kaggle no han sido comprobados directamente desde esta integración.

## Código de DefectVision v1.1

**La distribución completa está disponible en el ZIP anterior.** La carpeta de código descomprimido en GitHub es parcial; no se debe utilizar por sí sola para ejecutar la aplicación. Los siguientes seis archivos se incorporaron desde el ZIP original y se verificaron contra sus identificadores de contenido Git:

- [Servidor local](DefectVision/app.py) y [motor de inferencia](DefectVision/engine.py).
- [Interfaz HTML](DefectVision/web/index.html).
- [Inicio en Windows](DefectVision/Iniciar_Windows.bat) e [instalación de inferencia](DefectVision/Instalar_Inferencia.bat).
- [Notebook 18 de exportación de modelos](DefectVision/18_Exportar_Modelos_DefectVision.ipynb), también disponible en Kaggle.

Los archivos de configuración, datos de demostración, CSS y JavaScript, imágenes, pruebas y demás componentes se encuentran en el ZIP completo. Los pesos neuronales se recuperan por separado mediante el notebook 18.

## Estado de publicación

La aplicación v1.1 completa está publicada como ZIP y los 17 enlaces directos a Kaggle están incorporados. La consulta del código descomprimido y de los resultados seleccionados en GitHub es complementaria. Quedan pendientes la verificación independiente de acceso a todos los outputs de Kaggle, la inferencia real con los pesos originales y la transferencia de otros archivos locales de investigación. El dataset completo, los pesos pesados y el manuscrito se mantienen fuera del repositorio. Los recursos visuales se atribuyen a los autores del dataset según la documentación de licencia disponible.
