# seguridad

## Sesión y autorización

La sesión usa cookie HttpOnly; el frontend no administra bearer tokens. El flujo incluye cambio de contraseña temporal y TOTP. Las dependencias backend validan etapa y rol en cada operación. Los análisis se limitan al doctor asignado; administración requiere rol administrador.

## Datos del paciente

El documento se recibe en cuerpo POST, se normaliza y se convierte a seudónimo HMAC. No debe aparecer en URL, respuesta ni logs. Las imágenes se validan por contenido y se recodifican para quitar metadatos. La explicación LLM usa datos derivados del resultado sin enviar imagen/mapa.

## Controles adicionales

Nginx limita solicitudes por IP; la API normaliza errores y no filtra trazas; la bitácora registra acciones críticas; URLs firmadas limitan acceso a objetos; el modelo remoto se contrasta con revisión configurada. Ver `backend/app/core/seguridad.py`, `autenticacion.py`, `seudonimo.py`, routers y servicios de análisis para las reglas exactas.
