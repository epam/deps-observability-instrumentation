from dataclasses import dataclass, field

from deps_observability_instrumentation.extras.deps_settings import BaseSettings

__all__ = ["AzureSettings"]


@dataclass(init=False)
class AzureSettings(BaseSettings):
    conn_str: str = field(metadata={"env": "APPLICATION_INSIGHTS_CONNECTION_STRING"})
