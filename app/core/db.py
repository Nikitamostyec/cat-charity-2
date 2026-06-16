from sqlalchemy import create_engine
from sqlalchemy.ext.asyncio import (create_async_engine,
                                    AsyncSession,
                                    async_sessionmaker)
from sqlalchemy.orm import declarative_base, sessionmaker

from app.core.config import settings

# Асинхронный движок
async_engine = create_async_engine(settings.database_url, echo=True)
AsyncSessionLocal = async_sessionmaker(async_engine, class_=AsyncSession,
                                       expire_on_commit=False)

# Синхронный движок для миграций
sync_engine = create_engine(settings.sync_database_url, echo=True)
SyncSessionLocal = sessionmaker(sync_engine, expire_on_commit=False)

Base = declarative_base()


async def get_async_session() -> AsyncSession:
    async with AsyncSessionLocal() as session:
        yield session
