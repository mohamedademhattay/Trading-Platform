from datetime import datetime

from pydantic import BaseModel


class MarketTick(BaseModel):
    symbol: str
    timestamp: datetime
    price: float
    volume: float


class MarketStatus(BaseModel):
    status: str
    source: str
    active_streams: int
