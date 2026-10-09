from fastapi import APIRouter, Depends, HTTPException
from typing import List

from app.schemas.agent import AgentOut
from app.services.agent_service import AgentService
from app.db.session import get_db
from sqlalchemy.ext.asyncio import AsyncSession

router = APIRouter()
service = AgentService()


@router.get('/', response_model=List[AgentOut])
async def list_agents(db: AsyncSession = Depends(get_db)) -> List[AgentOut]:
    return await service.list_agents(db)


@router.get('/{agent_id}', response_model=AgentOut)
async def get_agent(agent_id: int, db: AsyncSession = Depends(get_db)) -> AgentOut:
    agent = await service.get_agent(db, agent_id)
    if not agent:
        raise HTTPException(status_code=404, detail='Agent non trouvé')
    return agent
