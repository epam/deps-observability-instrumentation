from functools import wraps
from types import MethodType
from typing import Callable, Optional

from opentelemetry.context import Context
from opentelemetry.trace import SpanKind, get_tracer
from opentelemetry.trace.propagation.tracecontext import TraceContextTextMapPropagator

from ..constants import TRACE_ID_HEADER, TRACER_NAME
from .interfaces import Message

__all__ = ["instrument_message_consuming"]


SubscribeMethod = Callable[[set[str], Callable, str], None]


def instrument_message_consuming(subscribe_method: SubscribeMethod) -> SubscribeMethod:  # noqa: WPS212
    def message_handler_decorator(handler: Callable) -> Callable:
        tracer = get_tracer(TRACER_NAME)

        def _get_message_type(message: Message) -> str:
            return (
                message.get_header("command_type")
                or message.get_header("event-type")
                or message.get_header("reply_type")
                or "Undefined"
            )

        def _get_message_destination(message: Message) -> str:
            return (
                message.get_header("command_destination")
                or message.get_header("event-aggregate-type")
                or message.get_header("commandreply_destination")
                or "Undefined"
            )

        def _extract_trace_context(message: Message) -> Optional[Context]:
            carrier = {"traceparent": traceparent} if (traceparent := message.get_header(TRACE_ID_HEADER)) else None

            return TraceContextTextMapPropagator().extract(carrier) if carrier else None

        @wraps(handler)
        def _wrapper(self, message: Message):
            message_type = _get_message_type(message)
            destination = _get_message_destination(message)

            with tracer.start_as_current_span(
                f"{message_type} receive",
                kind=SpanKind.CONSUMER,
                context=_extract_trace_context(message),
            ) as span:
                span.set_attribute("messaging.operation", "receive")
                span.set_attribute("messaging.message.id", message.get_id())
                span.set_attribute("messaging.message.type", message_type)
                span.set_attribute("messaging.destination.name", destination)

                return handler(message)

        return _wrapper

    @wraps(subscribe_method)
    def _wrapper(*args, **kwargs) -> None:
        channels, handler = args
        handler_class = handler.__self__
        bounded_hanlder = MethodType(message_handler_decorator(handler), handler_class)
        return subscribe_method(channels, bounded_hanlder, **kwargs)  # type: ignore

    return _wrapper
