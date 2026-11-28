# frontend

La SPA React/TypeScript centraliza navegación, guardas de etapa/rol, sesión y cliente HTTP. Las páginas cubren acceso, análisis, historial, casos recibidos, dashboards, usuarios/perfil, bitácora, monitoreo, métricas/logs, parámetros y reportes en Main.

* El cliente HTTP común está en `frontend/src/services/api.ts`; los servicios de dominio viven en `frontend/src/services/`.
* La autorización efectiva corresponde al backend, aunque el frontend oculte páginas por rol.
* El registro de integración está en [INTEGRACIONES\_FRONTEND-Main](/broken/pages/377bfb7c2cdb936d315532652d26d75e6aa46caa).
* [CONTRATOS\_API-referencia-Main](/broken/pages/2ad339499823a697cbe064b59016c11706f0b763) contiene propuestas/historial; contrastarlo con routers y schemas actuales.
