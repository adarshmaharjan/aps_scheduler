from database import AsyncSessionLocal, SystemLog
import logging

logger = logging.getLogger("uvicorn")


async def insert_log_entry():
    """
    Inserts a row into the database.
    With AsyncIOExecutor, this runs directly in the event loop.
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


# async def log_scheduler_execution(
#     job_id: str = "tick_tock", job_name: str = "insert_log_entry"
# ):
#     """
#     Logs scheduler job execution to the database.
#     """
#     async with AsyncSessionLocal() as session:
#         try:
#             scheduler_log = SchedulerLog(job_id=job_id, job_name=job_name)
#             session.add(scheduler_log)
#             await session.commit()
#             logger.info(f"✅ Scheduler Log: Job '{job_name}' executed")

#         except Exception as e:
#             logger.error(f"❌ Scheduler log insert failed: {e}")
#             await session.rollback()
