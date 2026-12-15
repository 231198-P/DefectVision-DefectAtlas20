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

Enlaces procedentes de la documentación original. Los experimentos E01–E13 están publicados en Kaggle según confirmación del autor; la verificación individual de sus enlaces queda pendiente.

## Resultados de prueba independiente

| Configuración | Exactitud de materiales | Exactitud de defectos | Acierto simultáneo |
| --- | ---: | ---: | ---: |
| E13 Maximum | 83,97 % | 77,00 % | 64,14 % |
| E13 Light | 83,15 % | 75,56 % | 62,50 % |

Fuente: evaluación final archivada de la investigación (1 952 imágenes). No constituyen resultados de validación externa industrial.

## Reproducción

Mantener las particiones y semilla originales; recuperar los notebooks de análisis y entrenamiento E01–E11, ejecutar E12 y E13 y, finalmente, la evaluación 16 y Grad-CAM 17. No utilizar el conjunto de prueba para ajustar hiperparámetros ni umbrales. DefectVision requiere los pesos originales en formato `.keras` para nuevas inferencias.

## Estado de publicación

Repositorio en preparación. El archivo base de la investigación contiene código de la aplicación, notebooks E12, E13, 16, 17 y 18 y resultados seleccionados. Su incorporación y la verificación de enlaces individuales están pendientes. El dataset completo, los pesos pesados y el manuscrito se mantendrán fuera de este repositorio. Los recursos visuales de terceros requieren verificar los permisos de redistribución.
