from database import AsyncSessionLocal, SystemLog
import logging

logger = logging.getLogger("uvicorn")


async def insert_log_entry():
    """
    Inserts a row into the database.
    This runs on the main event loop but awaits I/O, so it won't block requests.
    """
    async with AsyncSessionLocal() as session:
        try:
            new_log = SystemLog()
            session.add(new_log)
            await session.commit()
            # distinct log to show it's working
            logger.info("✅ DB Insert Triggered")
        except Exception as e:
            logger.error(f"❌ Insert failed: {e}")
            await session.rollback()
