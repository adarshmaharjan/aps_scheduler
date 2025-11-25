from typing import Any
from fastapi import FastAPI
from contextlib import asynccontextmanager
from apscheduler.schedulers.asyncio import AsyncIOScheduler  # type: ignore
from apscheduler.triggers.interval import IntervalTrigger  # type: ignore
from database import init_db
from jobs import insert_log_entry

# Scheduler setup
scheduler = AsyncIOScheduler()


@asynccontextmanager
async def lifespan(app: FastAPI):
    # 1. Initialize DB Tables
    await init_db()

    # 2. Add the 1-second job
    # id='tick_tock' ensures we don't duplicate this job on reload
    scheduler.add_job(  # type: ignore
        insert_log_entry,
        trigger=IntervalTrigger(seconds=10),
        id="tick_tock",
        replace_existing=True,
        max_instances=1,  # CRITICAL: If DB is slow, skip the next second's run
        coalesce=True,  # If app lags, don't pile up missed jobs
    )

    scheduler.start()
    print("🚀 Scheduler started: Writing to DB every second.")

    yield

    scheduler.shutdown()
    print("🛑 Scheduler shut down.")


app = FastAPI(lifespan=lifespan)


@app.get("/stats")
async def get_stats() -> dict[str, Any]:
    # A quick endpoint to verify data is growing
    from database import AsyncSessionLocal, SystemLog
    from sqlalchemy import select, func

    async with AsyncSessionLocal() as session:
        result = await session.execute(select(func.count(SystemLog.id)))
        count = result.scalar()

    return {"total_logs": count, "rate": "1 row/sec"}


@app.get("/shut-scheduler")
async def shut_scheduler() -> dict[str, str]:
    if scheduler.running:
        scheduler.shutdown()
        return {"status": "Scheduler shut down"}
    return {"status": "Scheduler was not running"}


@app.get("/start-scheduler")
async def start_scheduler() -> dict[str, str]:
    if not scheduler.running:
        scheduler.start()
        return {"status": "Scheduler started"}
    return {"status": "Scheduler was already running"}
