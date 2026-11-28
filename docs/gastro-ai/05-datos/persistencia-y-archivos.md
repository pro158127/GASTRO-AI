# persistencia y archivos

## PostgreSQL y Alembic

Modelos SQLAlchemy en `backend/app/models/`; acceso desde repositorios. Main contiene migraciones `0001` a `0005` en `backend/alembic/versions/`. La base se actualiza mediante Alembic, no `create_all`; inspeccionar las migraciones para conocer la evolución precisa.

Los dominios abarcan usuarios, sesiones y credenciales; casos seudonimizados, análisis, resultados, regiones, explicaciones y observaciones; modelo/métricas/configuración; reportes; bitácora, logs técnicos y traslados.

## MinIO

PostgreSQL conserva claves de objetos, no los bytes de imagen. MinIO aloja imágenes temporales y definitivas, mapas de calor y reportes. Las URLs firmadas tienen vencimiento. API/worker usan el endpoint interno y el navegador requiere el endpoint público.

## Carga inicial

Compose ejecuta migraciones, `scripts.init_storage` y `app.seed`. La carga inicial es repetible.
