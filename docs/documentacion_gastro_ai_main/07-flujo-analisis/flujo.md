# flujo

1. `POST /imagenes` recibe multipart, verifica formato/bytes/peso/dimensiones, limpia metadatos y guarda temporal en MinIO.
2. `POST /analisis` verifica dueño, expiración y uso único; seudonimiza el paciente, crea o encuentra caso, guarda análisis y lo encola.
3. Redis/Celery entrega tarea al worker y la API responde aceptación.
4. El worker verifica imagen, mide calidad, llama al Space Hugging Face, valida la revisión y respuesta, guarda resultados/regiones/mapas y aplica umbrales.
5. Tras guardar clasificación, se genera explicación independiente; fallo de LLM no borra el resultado.
6. El frontend consulta progreso y resultado; archivos se descargan desde MinIO con URL firmada.

Para la máquina de estados/códigos, consultar `backend/app/services/procesamiento.py`, `clasificacion.py`, `explicacion.py`, routers `analisis.py`, `imagenes.py`, `reportes.py` y sus schemas. Main también incorpora `eventos.py`; verificar los eventos emitidos y sus garantías en el código.
