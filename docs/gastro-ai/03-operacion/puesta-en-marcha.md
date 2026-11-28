# puesta en marcha

La guía completa está en [README-backend-Main](/broken/pages/8d217565e4410b4f786abb1278fb153afd3177c6); el [README raíz](file:///CS9qH3nV248nK7YXlh2P/0f973422-564a-46f0-a01c-ba5a7c12e41b/01-producto/README.md) cubre el stack completo.

## Servicios

Compose raíz: nginx, frontend, API, worker, `preparar`, PostgreSQL, Redis, MinIO y Mailpit de desarrollo. `preparar` ejecuta migraciones, crea bucket y seed antes de la API.

## Comandos

```bash
cp backend/.env.example backend/.env
docker compose up -d --build
docker compose ps
docker compose logs -f api
docker compose logs -f worker
```

## Configuración y soporte local

La plantilla está en `backend/.env.example`; los secretos locales no forman parte del ZIP. Web: `http://localhost`; salud: `/api/v1/health`; Swagger local: `http://localhost:8000/docs`; MinIO: puertos 9000/9001; Mailpit: 8025.
