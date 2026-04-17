from functools import wraps
from typing import Callable, Optional

from opentelemetry.trace import SpanKind, get_tracer
from opentelemetry.trace.propagation.tracecontext import TraceContextTextMapPropagator

from ..constants import TRACE_ID_HEADER, TRACER_NAME
from .interfaces import Message

__all__ = ["instrument_message_sending"]


def instrument_message_sending(handler: Callable[[str, Message], None]) -> Callable[[str, Message], None]:
    tracer = get_tracer(TRACER_NAME)

    def _get_message_type(message: Message) -> str:
        return (
            message.get_header("command_type")
            or message.get_header("event-type")
            or message.get_header("reply_type")
            or "Undefined"
        )

    def _get_traceparent() -> Optional[str]:
        carrier: dict[str, str] = {}

        TraceContextTextMapPropagator().inject(carrier=carrier)

        return carrier.get("traceparent")

    @wraps(handler)
    def _wrapper(destination: str, message: Message) -> None:
        message_type = _get_message_type(message)
        traceparent = _get_traceparent()

        with tracer.start_as_current_span(
            f"{message_type} publish",
            kind=SpanKind.PRODUCER,
        ) as span:
            if traceparent is None:
                traceparent = _get_traceparent()

            message.set_header(name=TRACE_ID_HEADER, value=traceparent)

            span.set_attribute("messaging.operation", "publish")
            span.set_attribute("messaging.message.id", message.get_id())
            span.set_attribute("messaging.message.type", message_type)
            span.set_attribute("messaging.destination.name", destination)

            return handler(destination, message)

    return _wrapper
