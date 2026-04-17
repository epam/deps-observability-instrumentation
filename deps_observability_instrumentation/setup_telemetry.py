import logging

from opentelemetry._logs import set_logger_provider
from opentelemetry.sdk._logs import LoggerProvider, LoggingHandler
from opentelemetry.sdk._logs.export import BatchLogRecordProcessor, LogExporter
from opentelemetry.sdk.resources import Resource
from opentelemetry.sdk.trace import TracerProvider
from opentelemetry.sdk.trace.export import BatchSpanProcessor, SpanExporter
from opentelemetry.trace import get_tracer_provider, set_tracer_provider

from deps_observability_instrumentation.exporters import ExportersFactory
from deps_observability_instrumentation.settings import InstrumentationSettings

__all__ = ["setup_instrumentation"]


def setup_logging(exporter: LogExporter, resource: Resource) -> None:
    logger_provider = LoggerProvider(resource=resource)
    set_logger_provider(logger_provider)

    logger_provider.add_log_record_processor(BatchLogRecordProcessor(exporter))

    if not (logger := logging.getLogger()).hasHandlers():
        logger.addHandler(logging.StreamHandler())
    logger.addHandler(LoggingHandler())


def setup_tracing(exporter: SpanExporter, resource: Resource) -> None:
    set_tracer_provider(TracerProvider(resource=resource))
    get_tracer_provider().add_span_processor(BatchSpanProcessor(exporter))


def setup_instrumentation() -> None:
    settings = InstrumentationSettings()

    resource = Resource.create(attributes={"service.name": settings.service_name})

    setup_tracing(ExportersFactory.make_trace_exporter(), resource)
    setup_logging(ExportersFactory.make_log_exporter(), resource)
