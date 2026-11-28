# arquitectura

## Vista general

Gastro-AI se despliega como monolito modular con API FastAPI y worker Celery. Nginx enruta la SPA y `/api/v1`; PostgreSQL guarda estado estructurado; MinIO conserva imágenes y artefactos; Redis transporta trabajos. El worker integra inferencia remota y explicación. Ver el documento íntegro [ARCHITECTURE de Main](/broken/pages/ac791522ccc2a423d09f7d74bcac8a0f591d07ce).

## Capas

| Capa         | Ruta                                      | Responsabilidad                              |
| ------------ | ----------------------------------------- | -------------------------------------------- |
| Entrada HTTP | `backend/app/main.py`, `app/api/routers/` | Montaje, contratos y dependencias de acceso. |
| Schemas      | `backend/app/schemas/`                    | Validación/serialización Pydantic.           |
| Servicios    | `backend/app/services/`                   | Reglas de dominio y coordinación.            |
| Repositorios | `backend/app/repositories/`               | Persistencia SQLAlchemy.                     |
| Modelos      | `backend/app/models/`                     | Entidades relacionales.                      |
| Adaptadores  | `backend/app/adapters/`                   | S3, Celery, SMTP, inferencia y LLM.          |
| Worker       | `backend/app/workers/`                    | Tareas asíncronas.                           |

## Integraciones y eventos

Navegador → nginx → frontend/API. API → PostgreSQL, MinIO y Redis. Redis → Celery worker → Space HF/proveedor LLM. Main incluye `eventos.py` y `GET /api/v1/eventos`; leer router y servicio de eventos para conocer contrato y comportamiento exactos.
