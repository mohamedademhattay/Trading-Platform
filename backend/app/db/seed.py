import asyncio
from datetime import datetime

from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from app.db.base import Base
from app.db.session import engine, async_session
from app.models.agent import Agent


SEED_AGENTS = [
    {
        'name': '  TX-001',
        'subtitle': 'Scalping Forex',
        'specialty': 'Forex',
        'risk_level': 'Modéré',
        'monthly_return': 4.2,
        'win_rate': 74.0,
        'max_drawdown': 8.0,
        'clients': 128,
        'aum': 5.2,
        'tenure': '18 mois',
        'commission_rate': 0.20,
        'min_investment': 2500.0,
        'lock_period_days': 30,
        'description': 'Stratégie de scalping Forex à risque maîtrisé.',
    },
    {
        'name': 'TX-002',
        'subtitle': 'Swing Trader',
        'specialty': 'Indices',
        'risk_level': 'Élevé',
        'monthly_return': 6.8,
        'win_rate': 68.0,
        'max_drawdown': 12.0,
        'clients': 94,
        'aum': 3.9,
        'tenure': '24 mois',
        'commission_rate': 0.20,
        'min_investment': 5000.0,
        'lock_period_days': 60,
        'description': 'Stratégies swing indices avec approche macroéconomique.',
    },
    {
        'name': 'TX-003',
        'subtitle': 'Algo Conservative',
        'specialty': 'Mixte',
        'risk_level': 'Faible',
        'monthly_return': 2.1,
        'win_rate': 81.0,
        'max_drawdown': 4.0,
        'clients': 176,
        'aum': 6.5,
        'tenure': '30 mois',
        'commission_rate': 0.18,
        'min_investment': 1500.0,
        'lock_period_days': 30,
        'description': 'Gestion algorithmique faible volatilité sur plusieurs marchés.',
    },
    {
        'name': 'TX-004',
        'subtitle': 'Crypto Trader',
        'specialty': 'Crypto',
        'risk_level': 'Très élevé',
        'monthly_return': 11.4,
        'win_rate': 61.0,
        'max_drawdown': 18.0,
        'clients': 58,
        'aum': 2.4,
        'tenure': '14 mois',
        'commission_rate': 0.25,
        'min_investment': 4000.0,
        'lock_period_days': 45,
        'description': 'Trader crypto agressif avec allocation dynamique en altcoins.',
    },
    {
        'name': 'TX-005',
        'subtitle': 'Dividende & ETF',
        'specialty': 'Commodités',
        'risk_level': 'Très faible',
        'monthly_return': 1.4,
        'win_rate': 88.0,
        'max_drawdown': 2.0,
        'clients': 212,
        'aum': 7.7,
        'tenure': '42 mois',
        'commission_rate': 0.15,
        'min_investment': 1000.0,
        'lock_period_days': 15,
        'description': 'Stratégie rendement durable à base d’ETF et dividendes.',
    },
    {
        'name': 'TX-006',
        'subtitle': 'Commodités',
        'specialty': 'Commodités',
        'risk_level': 'Modéré',
        'monthly_return': 5.5,
        'win_rate': 71.0,
        'max_drawdown': 9.0,
        'clients': 132,
        'aum': 4.3,
        'tenure': '20 mois',
        'commission_rate': 0.18,
        'min_investment': 3000.0,
        'lock_period_days': 30,
        'description': 'Opérations sur énergie et métaux avec couplage hedging.',
    },
]


async def init_db() -> None:
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)

    async with async_session() as session:
        for data in SEED_AGENTS:
            existing = await session.execute(select(Agent).where(Agent.name == data['name']))
            if existing.scalars().first() is None:
                agent = Agent(**data)
                session.add(agent)
        await session.commit()


if __name__ == '__main__':
    asyncio.run(init_db())
