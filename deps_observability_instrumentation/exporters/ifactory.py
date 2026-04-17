from typing import Protocol

from opentelemetry.sdk._logs.export import LogExporter
from opentelemetry.sdk.trace.export import SpanExporter

__all__ = ["IFactory"]


class IFactory(Protocol):
    @classmethod
    def make_log_exporter(cls) -> LogExporter:
        pass

    @classmethod
    def make_trace_exporter(cls) -> SpanExporter:
        pass
