from fastapi import APIRouter

from app.api.routes import events, health, sales

api_router = APIRouter()
api_router.include_router(health.router)
api_router.include_router(events.router)
api_router.include_router(sales.router)
