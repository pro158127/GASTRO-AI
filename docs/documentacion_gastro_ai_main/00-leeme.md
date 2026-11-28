# 00 LEEME

**Revisión documentada:** `79d6728ac382e2e97161d9c27b5efaba40cf2802` · 2026-11-28 · Merge PR #331: integración CI aprobada por el líder.

Este paquete organiza la documentación técnica de `pro158127/GASTRO-AI` según el estado de `Main`. Incluye páginas guía y referencias conservadas desde esa revisión. No incluye código ejecutable, datos de pacientes, secretos ni archivos de entorno locales.

## Índice

1. [Producto y alcance](/broken/pages/f0a90389166ad24c00c842821f99b86266b5411f)
2. [Arquitectura y módulos](/broken/pages/ca8303f88ea1d6526396e574bc2c023ca3d81631)
3. [Puesta en marcha](/broken/pages/8eb3995f4e10f417393f37f2b790595e9722ab76)
4. [Catálogo API de Main](/broken/pages/6c291a8c15640ee1c9ea975c8d93f9767dc690a5)
5. [Datos y archivos](/broken/pages/9444959488b8b1a86b458b1f44ff305ecfcbd2af)
6. [Seguridad y privacidad](/broken/pages/6cb32a6722be68bddb8fe18a75c8f20a1305a234)
7. [Flujo de análisis](/broken/pages/3a93cd7bc217d4cbef431d4b9db82da8ec70a2d8)
8. [Frontend e integraciones](/broken/pages/ec49ab14cad3828429901f6bf1507d6bcf11c702)
9. [Pruebas y calidad](/broken/pages/926419cff7c137028552dd227c84141bd58ab231)
10. [Modelo CNN](/broken/pages/4b7a93afe62a9a4ef02d102bef80df9678ea9857)
11. [Estado funcional de Main](/broken/pages/34bbfada5d03c09c8d1d29f8ff4bb9e73ab3ff27)
12. [Mapa de referencias de Main](/broken/pages/ffeb8b0824a9edc366aa450c2aa42becd1a1e847)

## Cómo interpretar las referencias

* El catálogo API se extrajo de los routers de `backend/app/api/routers/` en esta revisión. La especificación efectiva de cuerpos y respuestas está en los schemas y routers del mismo commit.
* `ARCHITECTURE.md` y `frontend/CONTRATOS_API.md` se incluyen sin alteraciones para trazabilidad, pero pueden contener resúmenes previos. Ante diferencias, prevalecen routers, schemas, servicios y pantallas de Main.
* Los informes de pruebas incluidos documentan ejecuciones concretas con su fecha y alcance; no se extrapolan automáticamente a cambios posteriores.
* No se corrieron pruebas al generar este paquete.
