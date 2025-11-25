from typing import Any

class AsyncIOScheduler:
    def __init__(
        self,
        jobstores: Any = ...,
        executors: Any = ...,
        job_defaults: Any = ...,
        timezone: Any = ...,
    ) -> None: ...
    def start(self, paused: bool = ...) -> None: ...
    def shutdown(self, wait: bool = ...) -> None: ...
    def add_job(
        self,
        func: Any,
        trigger: Any = ...,
        args: Any = ...,
        kwargs: Any = ...,
        id: Any = ...,
        name: Any = ...,
        misfire_grace_time: Any = ...,
        coalesce: Any = ...,
        max_instances: Any = ...,
        next_run_time: Any = ...,
        jobstore: str = ...,
        executor: str = ...,
        replace_existing: bool = ...,
    ) -> Any: ...
