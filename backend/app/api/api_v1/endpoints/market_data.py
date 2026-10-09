from fastapi import APIRouter
from typing import List

from app.schemas.market import MarketStatus, MarketTick
from app.services.market_data import MarketDataService

router = APIRouter()


@router.get("/status", response_model=MarketStatus)
async def status() -> MarketStatus:
    return {"status": "ok", "source": "mock", "active_streams": 0}


@router.get("/ticks", response_model=List[MarketTick])
async def recent_ticks(limit: int = 50) -> List[MarketTick]:
    service = MarketDataService()
    return await service.get_recent_ticks(limit=limit)
