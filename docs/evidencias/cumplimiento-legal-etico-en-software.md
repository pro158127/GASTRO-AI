# Controles éticos y de privacidad implementados en Gastro-AI

**Issue relacionada:** [#74 — Cumplimiento legal y ético](https://github.com/pro158127/GASTRO-AI/issues/74)  
**Rama base revisada:** `testing/qa-branch`, commit `9ca0b728dd58aa27553133d98b705d46959395fd`

## Alcance de esta evidencia

Este documento explica qué medidas aplica el software durante la carga, el análisis y la presentación de resultados. La evidencia se limita al comportamiento que se puede rastrear en el código y en la documentación del modelo. No constituye una certificación legal, una aprobación de un comité de ética ni una autorización para usar cualquier conjunto de datos o imagen clínica.

## Medidas implementadas en el software

| Necesidad de uso | Medida observable | Referencia |
|---|---|---|
| Informar al profesional sobre el uso previsto | La interfaz mantiene un aviso de que Gastro-AI es académico y experimental, no es un dispositivo médico, no emite diagnósticos y requiere interpretación de un profesional de salud. El resultado se describe como valoración preventiva probabilística. | [AvisoExperimental.tsx](../../frontend/src/components/AvisoExperimental.tsx) |
| Reducir la exposición del número de documento | El número se normaliza y se usa en memoria para calcular un seudónimo HMAC-SHA-256 con una clave de configuración. El código indica que el número sin transformar no se guarda, no se registra en los logs y no se devuelve. La base de datos usa el seudónimo y la versión de clave. | [seudonimo.py](../../backend/app/core/seudonimo.py), [analisis.py](../../backend/app/services/analisis.py) |
| Limitar los tipos de imagen y quitar metadatos del archivo | El servidor acepta JPEG o PNG, verifica tamaño y resolución y vuelve a codificar la imagen sin EXIF, ICC ni textos incrustados. El nombre original se muestra en la respuesta de carga, pero el servicio indica que no lo persiste. | [verificadores_imagen.py](../../backend/app/services/verificadores_imagen.py), [imagenes.py](../../backend/app/services/imagenes.py), [router de imágenes](../../backend/app/api/routers/imagenes.py) |
| Restringir el acceso a la carga | El endpoint de imágenes usa una sesión con rol de doctor. La imagen temporal queda asociada al propietario y la API comprueba que sea el mismo doctor quien la consuma. | [router de imágenes](../../backend/app/api/routers/imagenes.py), [imagenes.py](../../backend/app/services/imagenes.py) |
| Controlar la vida de la carga temporal | La imagen pendiente de análisis se guarda bajo el prefijo temporal de MinIO, vence a los 30 minutos según la configuración de la API y tiene una regla de limpieza del prefijo temporal al día. Al solicitar el análisis, la copia temporal se elimina después de mover la imagen limpia al registro del análisis. | [config.py](../../backend/app/core/config.py), [almacen.py](../../backend/app/adapters/almacen.py), [analisis.py](../../backend/app/services/analisis.py) |
| Proteger el envío al servicio de inferencia | El adaptador exige HTTPS y credenciales, usa un nombre genérico para el archivo enviado y desactiva redirecciones para no reenviar credenciales a otro destino. El servicio de inferencia requiere autenticación y su código no imprime imágenes ni predicciones en logs. El endpoint realiza inferencia; el código de este servicio no ejecuta entrenamiento. | [inferencia.py](../../backend/app/adapters/inferencia.py), [servicio de inferencia](../../Model_CNN/Code-to-deploy-model/app.py) |
| Identificar las fuentes de datos usadas para el modelo | La documentación identifica EGID, GastroHUN e HyperKvasir como fuentes públicas, remite a sus términos originales y ofrece un archivo de créditos con enlaces de origen y licencias para las imágenes de verificación. El README separa la licencia del código y los pesos de las licencias originales de las imágenes. | [README del modelo](../../Model_CNN/Code-to-deploy-model/README.md), [créditos de imágenes](../../Model_CNN/Code-to-deploy-model/imagenes_reales-20261112T211804Z-1-001/imagenes_reales/CREDITOS.md) |

## Límites que deben leerse junto con las medidas

- Quitar EXIF, ICC y textos del archivo no elimina identificadores que pudieran estar visibles dentro de los píxeles. Por eso la operación descrita es una limpieza de metadatos y una reducción de exposición; no prueba anonimización irreversible de la imagen.
- El HMAC protege el número directo en la base de datos, pero el resultado es un seudónimo. No debe presentarse como anonimización total.
- La imagen limpia pasa al prefijo `analisis/` para conservar el análisis y su historial. En el código revisado no encontré un plazo automático de eliminación para esos objetos; el vencimiento de 30 minutos y la regla de un día aplican a `tmp/`.
- La inferencia envía la imagen limpia a un servicio externo configurado por HTTPS. El código demuestra el transporte autenticado, pero no demuestra por sí solo las reglas de retención o tratamiento de la plataforma que aloja ese servicio.
- La pantalla de carga no contiene un paso que capture consentimiento. Los controles del software tampoco prueban consentimiento, restricciones de uso o aprobación ética para cada fuente de datos.
- Las referencias de origen y licencias del archivo de créditos documentan atribución para los conjuntos mencionados; no sustituyen una revisión de las condiciones aplicables a cada dataset ni acreditan una aprobación ética institucional.

## Cómo se relaciona con la issue #74

La aplicación aporta medidas técnicas para limitar la exposición de datos, restringir el acceso, comunicar el uso experimental y controlar el envío de imágenes al modelo. Este Markdown deja esas medidas vinculadas al código. La evidencia de derechos, consentimiento o aprobación ética de cada dataset es un aspecto distinto y no se deduce únicamente de que el software aplique estos controles.
