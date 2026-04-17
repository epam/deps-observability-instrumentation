from azure.monitor.opentelemetry.exporter import (
    AzureMonitorLogExporter,
    AzureMonitorTraceExporter,
)

from ..ifactory import IFactory
from .settings import AzureSettings

__all__ = ["AzureExportersFactory"]


class AzureExportersFactory(IFactory):
    _settings = AzureSettings()

    @classmethod
    def make_log_exporter(cls) -> AzureMonitorLogExporter:
        return AzureMonitorLogExporter.from_connection_string(**cls._settings.dict())

    @classmethod
    def make_trace_exporter(cls) -> AzureMonitorTraceExporter:
        return AzureMonitorTraceExporter.from_connection_string(**cls._settings.dict())
