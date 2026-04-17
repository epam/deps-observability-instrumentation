from opentelemetry.exporter.otlp.proto.grpc._log_exporter import OTLPLogExporter
from opentelemetry.exporter.otlp.proto.http.trace_exporter import OTLPSpanExporter

from ..ifactory import IFactory
from .settings import OTLPExporterSettings

__all__ = ["OTLPExportersFactory"]


class OTLPExportersFactory(IFactory):
    _settings = OTLPExporterSettings()

    @classmethod
    def make_log_exporter(cls) -> OTLPLogExporter:
        return OTLPLogExporter(
            endpoint=cls._settings.log_endpoint,
            insecure=cls._settings.insecure,
            timeout=cls._settings.timeout,
        )

    @classmethod
    def make_trace_exporter(cls) -> OTLPSpanExporter:
        return OTLPSpanExporter(endpoint=cls._settings.trace_endpoint, timeout=cls._settings.timeout)
