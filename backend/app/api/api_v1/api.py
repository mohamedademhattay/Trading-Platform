from fastapi import APIRouter

from app.api.api_v1.endpoints import agents, market_data

api_router = APIRouter()
api_router.include_router(market_data.router, prefix="/market", tags=["market"])
api_router.include_router(agents.router, prefix="/agents", tags=["agents"])
