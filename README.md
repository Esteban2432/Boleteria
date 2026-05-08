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

