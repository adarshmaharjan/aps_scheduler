from apscheduler.schedulers.asyncio import AsyncIOScheduler
from apscheduler.jobstores.sqlalchemy import SQLAlchemyJobStore
from apscheduler.executors.asyncio import AsyncIOExecutor

# Use a persistent job store so jobs survive app restarts
jobstores = {"default": SQLAlchemyJobStore(url="sqlite:///jobs.sqlite")}

# Configure async executor to run jobs in the event loop instead of thread pool
executors = {"default": AsyncIOExecutor()}

# Initialize the scheduler with the job store and async executor
scheduler = AsyncIOScheduler(jobstores=jobstores, executors=executors)
