from fastapi import APIRouter
from app.api.endpoints import cases, escalations, logs, system, users

api_router = APIRouter()

api_router.include_router(users.router, prefix="/users", tags=["users"])
api_router.include_router(cases.router, prefix="/cases", tags=["cases"])
api_router.include_router(escalations.router, prefix="/escalations", tags=["escalations"])
api_router.include_router(logs.router, prefix="/logs", tags=["logs"])
api_router.include_router(system.router, prefix="/system", tags=["system"])
