from datetime import datetime, timezone
from typing import List

from app.schemas.market import MarketTick


class MarketDataService:
    async def get_recent_ticks(self, limit: int = 50) -> List[MarketTick]:
        now = datetime.now(timezone.utc)
        return [
            MarketTick(
                symbol="BTCUSDT",
                timestamp=now,
                price=60000.0 + i * 10,
                volume=1.0 + i * 0.5,
            )
            for i in range(limit)
        ]
