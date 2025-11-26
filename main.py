from typing import Any
from fastapi import FastAPI
from contextlib import asynccontextmanager
from apscheduler.triggers.interval import IntervalTrigger  # type: ignore
from database import init_db
from jobs import insert_log_entry
from scheduler import scheduler

import logging

logger = logging.getLogger("uvicorn")


@asynccontextmanager
async def lifespan(app: FastAPI):
    # 1. Initialize DB Tables
    await init_db()

    # 2. Add the job to insert system logs
    scheduler.add_job(  # type: ignore
        insert_log_entry,
        trigger=IntervalTrigger(seconds=10),
        id="tick_tock",
        replace_existing=True,
        max_instances=1,
        coalesce=True,
    )

    scheduler.start()
    logger.info("🚀 Scheduler started: Writing to DB every 10 seconds.")

    yield

    scheduler.shutdown()
    logger.info("🛑 Scheduler shut down.")


app = FastAPI(lifespan=lifespan)


@app.get("/stats")
async def get_stats() -> dict[str, Any]:
    # A quick endpoint to verify data is growing
    from database import AsyncSessionLocal, SystemLog, SchedulerLog
    from sqlalchemy import select, func

    async with AsyncSessionLocal() as session:
        system_logs_result = await session.execute(select(func.count(SystemLog.id)))
        system_logs_count = system_logs_result.scalar()

        scheduler_logs_result = await session.execute(
            select(func.count(SchedulerLog.id))
        )
        scheduler_logs_count = scheduler_logs_result.scalar()

    return {
        "total_system_logs": system_logs_count,
        "total_scheduler_logs": scheduler_logs_count,
        "rate": "1 row/10 sec per job",
    }


@app.get("/shut-scheduler")
async def shut_scheduler() -> dict[str, str]:
    if scheduler.running:  # type: ignore
        scheduler.shutdown()
        return {"status": "Scheduler shut down"}
    return {"status": "Scheduler was not running"}


@app.get("/start-scheduler")
async def start_scheduler() -> dict[str, str]:
    if not scheduler.running:  # type: ignore
        scheduler.start()
        return {"status": "Scheduler started"}
    return {"status": "Scheduler was already running"}
