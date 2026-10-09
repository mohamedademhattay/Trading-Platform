from datetime import datetime
from typing import List

from pydantic import BaseModel


class AgentBase(BaseModel):
    name: str
    subtitle: str
    specialty: str
    risk_level: str
    monthly_return: float
    win_rate: float
    max_drawdown: float
    clients: int
    aum: float
    tenure: str
    commission_rate: float
    min_investment: float
    lock_period_days: int
    description: str


class AgentOut(AgentBase):
    id: int
    created_at: datetime
    performance: List[float]

    class Config:
        orm_mode = True
