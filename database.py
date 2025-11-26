from sqlalchemy.ext.asyncio import create_async_engine, async_sessionmaker
from sqlalchemy.orm import DeclarativeBase
from sqlalchemy import Column, Integer, DateTime, func

# Note the protocol: sqlite+aiosqlite
DATABASE_URL = "sqlite+aiosqlite:///./app_data.db"

engine = create_async_engine(DATABASE_URL, echo=False)
AsyncSessionLocal = async_sessionmaker(bind=engine, expire_on_commit=False)


class Base(DeclarativeBase):
    pass


# A simple model to store timestamps
class SystemLog(Base):
    __tablename__ = "system_logs"
    id = Column(Integer, primary_key=True, index=True)
    created_at = Column(DateTime(timezone=True), server_default=func.now())


# Model to store scheduler information
class SchedulerLog(Base):
    __tablename__ = "scheduler_logs"
    id = Column(Integer, primary_key=True, index=True)
    job_id = Column(Integer, nullable=True)
    job_name = Column(Integer, nullable=True)
    executed_at = Column(DateTime(timezone=True), server_default=func.now())


async def init_db():
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)
