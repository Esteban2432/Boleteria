# Boleteria

Backend simple de boleteria con FastAPI y SQLite.

## Stack

- Python 3.11+
- FastAPI
- SQLite
- SQLAlchemy 2.x

## Endpoints iniciales

- `GET /health`
- `GET /events`
- `POST /events`
- `POST /sales`

- `POST /auth/login` (devuelve JWT para admin)

`POST /events` y `POST /sales` requieren el header `X-Admin-Token`.

## Arranque local

1. Crear un entorno virtual.
2. Instalar dependencias del `pyproject.toml`.
3. Definir `ADMIN_TOKEN` en `.env` si quieres cambiar el valor por defecto.
4. Ejecutar la app con `uvicorn app.main:app --reload`.

## Migraciones

El proyecto usa Alembic para migraciones. Para generar la migración inicial y aplicarla:

1. Instalar Alembic (si no está):

```powershell
python -m pip install alembic
```

2. Crear una revisión autogenerada y aplicarla:

```powershell
alembic revision --autogenerate -m "initial"
alembic upgrade head
```

Nota: Alembic toma la URL de la base de datos definida en `alembic.ini` o puedes exportar `SQLALCHEMY_URL`.

## Notas

- La base de datos se crea de forma automática al arrancar por primera vez.
- El MVP trabaja con cupos generales, no con asientos numerados.

## Ajustes de base de datos (SQLite)

Para mejorar la concurrencia en entornos con múltiples clientes o hilos, este proyecto activa el modo WAL (Write-Ahead Logging) y ajusta algunos pragmas de SQLite en `app/db/session.py`.

- ¿Por qué WAL?: WAL reduce bloqueos de lectura/escritura y mejora concurrencia en cargas mixtas (lecturas concurrentes con escrituras).
- Pragmas aplicados: `journal_mode=WAL`, `synchronous=NORMAL`, `busy_timeout=5000` (ms).

Recomendaciones:

- Desarrollo/local: los ajustes aplicados son seguros para entornos locales y entornos de staging.
- Producción: si piensas usar una única base SQLite en producción, considera:
	- Asegurar copias de seguridad periódicas (WAL requiere también respaldos del archivo WAL).
	- Evaluar migrar a un RDBMS cliente/servidor (Postgres/MySQL) para escalabilidad y replicación.

Cómo verificar que WAL está activo (desde Python o `sqlite3`):

```powershell
sqlite3 boleteria.db "PRAGMA journal_mode;"
```

Si necesitas revertir el comportamiento a modo tradicional (rollback): edita `app/db/session.py` y elimina o comenta el `PRAGMA journal_mode=WAL`.

## Desarrollo - pasos útiles

- Ejecutar tests (con PYTHONPATH):

```powershell
$env:PYTHONPATH = '.'; pytest -q
```

- Ejecutar la aplicación:

```powershell
uvicorn app.main:app --reload
```

Si quieres que añada una sección de `secrets`/`.env.example` para variables como `ADMIN_TOKEN` y `JWT_SECRET`, dímelo y la agrego.

