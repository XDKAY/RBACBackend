from typing import AsyncGenerator

from sqlalchemy.ext.asyncio import create_async_engine, async_sessionmaker, AsyncSession

from app.core.settings.config import config
from app.infostructure.db.base import Base
from app.infostructure.db.models.users import Users


engine = create_async_engine(url=config.db.url)
SessionLocal = async_sessionmaker(engine, class_=AsyncSession)


async def connect():
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)


async def disconnect():
    await engine.dispose()


async def get_db_session() -> AsyncGenerator[AsyncSession, None]:
    async with SessionLocal() as session:
        yield session
