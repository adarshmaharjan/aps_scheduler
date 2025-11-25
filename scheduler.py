from apscheduler.schedulers.asyncio import AsyncIOScheduler
from apscheduler.jobstores.sqlalchemy import SQLAlchemyJobStore

# Use a persistent job store so jobs survive app restarts
jobstores = {"default": SQLAlchemyJobStore(url="sqlite:///jobs.sqlite")}

# Initialize the scheduler with the job store
scheduler = AsyncIOScheduler(jobstores=jobstores)
