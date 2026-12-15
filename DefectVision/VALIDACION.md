# Verificación 1.1.0

- Seis pruebas unitarias superadas.
- Regresión de ambos perfiles contra probabilidades archivadas de 1 952 muestras: coincidencia exacta de probabilidades, clases y aceptación; no se repitió inferencia neuronal.
- Servidor local consultado mediante HTTP. Sintaxis Python y JavaScript comprobada.
- Interacción Chromium probada con HTML/CSS/JS reales y respuestas JSON capturadas de la API: cambio de perfil antes de concluir la inicialización, carga de una foto local y vista previa, consulta archivada y cambio de perfil, habilitación de exportación. Sin errores JavaScript en esa prueba. La navegación directa de Chromium a localhost está bloqueada por las políticas del entorno; no equivale a una prueba integral en Windows.
- E11 recuperado del checkpoint epoch_018.keras: SHA-256 idéntico al de la configuración original de E13. No se modificó el modelo.
- No se dispone de TensorFlow ni de los otros siete pesos aquí. Inferencia de fotografías nuevas y consumo de RAM aún sin verificar. No se retocaron modelos, pesos de combinación, políticas TTA, umbrales ni calibración.
