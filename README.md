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

## Notas

- La base de datos se crea de forma automática al arrancar por primera vez.
- El MVP trabaja con cupos generales, no con asientos numerados.

