from functools import wraps
from typing import Any, Callable, Optional

from opentelemetry.trace import SpanKind, get_tracer
from opentelemetry.trace.propagation.tracecontext import TraceContextTextMapPropagator

from ..constants import TRACE_ID_HEADER, TRACER_NAME

__all__ = ["instrument_request_sending"]


def instrument_request_sending(sender: Callable[..., Any]) -> Callable[..., Any]:
    tracer = get_tracer(TRACER_NAME)

    def _get_traceparent() -> Optional[str]:
        carrier: dict[str, str] = {}

        TraceContextTextMapPropagator().inject(carrier=carrier)

        return carrier.get("traceparent")

    @wraps(sender)
    def _wrapper(request, *args, **kwargs) -> None:
        traceparent = _get_traceparent()

        with tracer.start_as_current_span(
            f"Outgoing {request.method} {request.url}",
            kind=SpanKind.PRODUCER,
        ) as span:
            if traceparent is None:
                traceparent = _get_traceparent()

            request.headers[TRACE_ID_HEADER] = traceparent if traceparent is not None else ""

            span.set_attribute("http.request.method", request.method)
            span.set_attribute("url.full", request.url)
            span.set_attribute("request.direction", "outgoing")

            return sender(request, *args, **kwargs)

    return _wrapper
