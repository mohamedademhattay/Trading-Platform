from sqlalchemy import Column, DateTime, Float, Integer, String

from app.db.base import Base


class MarketTick(Base):
    __tablename__ = "market_ticks"

    id = Column(Integer, primary_key=True, index=True)
    symbol = Column(String, index=True, nullable=False)
    timestamp = Column(DateTime(timezone=True), index=True, nullable=False)
    price = Column(Float, nullable=False)
    volume = Column(Float, nullable=False)
