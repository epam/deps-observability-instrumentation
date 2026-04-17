from dataclasses import dataclass

from deps_observability_instrumentation.exporters import ExporterType
from deps_observability_instrumentation.extras.deps_settings import BaseSettings

__all__ = ["InstrumentationSettings"]


@dataclass(init=False)
class InstrumentationSettings(BaseSettings):
    exporter_type: ExporterType
    service_name: str = "Default"
