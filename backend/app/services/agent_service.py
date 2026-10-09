from typing import List

from app.crud.agents import get_agents, get_agent_by_id
from app.db.session import get_db
from app.models.agent import Agent
from sqlalchemy.ext.asyncio import AsyncSession


class AgentService:
    async def list_agents(self, db: AsyncSession) -> List[Agent]:
        return await get_agents(db)

    async def get_agent(self, db: AsyncSession, agent_id: int) -> Agent | None:
        return await get_agent_by_id(db, agent_id)
