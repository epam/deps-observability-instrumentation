from dataclasses import dataclass
from typing import Optional

from deps_observability_instrumentation.extras.deps_settings import BaseSettings

__all__ = ["OTLPExporterSettings"]


@dataclass(init=False)
class OTLPExporterSettings(BaseSettings):
    log_endpoint: Optional[str] = None
    trace_endpoint: Optional[str] = None
    insecure: Optional[bool] = None
    timeout: Optional[int] = None

    class Config:
        env_prefix = "OTLP_"
