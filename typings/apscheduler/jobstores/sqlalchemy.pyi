from typing import Any

class SQLAlchemyJobStore:
    def __init__(
        self,
        url: str = ...,
        engine: Any = ...,
        tablename: str = ...,
        metadata: Any = ...,
        pickle_protocol: int = ...,
        tableschema: str = ...,
        engine_options: Any = ...,
    ) -> None: ...
