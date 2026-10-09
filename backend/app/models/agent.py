from datetime import datetime

from sqlalchemy import Column, DateTime, Float, Integer, JSON, String, Text

from app.db.base import Base


class Agent(Base):
    __tablename__ = 'agents'

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(128), nullable=False)
    subtitle = Column(String(128), nullable=False)
    specialty = Column(String(64), nullable=False)
    risk_level = Column(String(32), nullable=False)
    monthly_return = Column(Float, nullable=False)
    win_rate = Column(Float, nullable=False)
    max_drawdown = Column(Float, nullable=False)
    clients = Column(Integer, default=0)
    aum = Column(Float, default=0.0)
    tenure = Column(String(32), nullable=False)
    commission_rate = Column(Float, default=0.2)
    min_investment = Column(Float, default=1000.0)
    lock_period_days = Column(Integer, default=30)
    performance = Column(JSON, default=list, nullable=False)
    description = Column(Text, nullable=True)
    created_at = Column(DateTime, default=datetime.utcnow)
