from fastapi import APIRouter

from app.api.routes import events, health, sales, auth

api_router = APIRouter()
api_router.include_router(health.router)
api_router.include_router(events.router)
api_router.include_router(sales.router)
api_router.include_router(auth.router)
