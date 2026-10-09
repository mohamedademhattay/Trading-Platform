from typing import List

from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from app.models.agent import Agent


async def get_agents(db: AsyncSession) -> List[Agent]:
    result = await db.execute(select(Agent).order_by(Agent.monthly_return.desc()))
    return result.scalars().all()


async def get_agent_by_id(db: AsyncSession, agent_id: int) -> Agent | None:
    result = await db.execute(select(Agent).where(Agent.id == agent_id))
    return result.scalars().first()
