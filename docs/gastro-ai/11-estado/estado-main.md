# estado main

**Fuente:** commit `79d6728ac382e2e97161d9c27b5efaba40cf2802` (2026-11-28). Este estado es posterior al GitBook consultado.

## Routers expuestos

`admin_bitacora, admin_dashboard, admin_monitoreo, admin_usuarios, analisis, api, auth, casos_recibidos, catalogos, configuracion, dashboard, eventos, health, imagenes, pacientes, perfil, reportes`

El catálogo detecta **56 operaciones HTTP** en los routers de Main. Incluye rutas de autenticación, perfil, administración, casos recibidos, catálogos/pacientes, análisis, dashboards, eventos, monitoreo y reportes. La presencia de una ruta no prueba por sí sola que esté desplegada o validada con proveedores productivos.

## Interfaz

Main contiene páginas de análisis, historial, bandeja de casos recibidos, dashboard clínico/técnico, usuarios y perfil, bitácora, estado operativo, métricas/logs, parámetros y reportes. El registro frontend incluye las historias verificadas y limitaciones conocidas.

## Diferencias frente al GitBook público revisado

La portada del GitBook indicaba corte 9-nov-2026, commit `8b22250`, 35 endpoints, 298 pruebas/98 % cobertura, y marcaba varios módulos como pendientes. Main aquí documentado es posterior: contiene routers de eventos, dashboard, monitoreo, reportes y casos recibidos, además de páginas frontend de esos dominios. No atribuir las cifras antiguas al commit de Main.
